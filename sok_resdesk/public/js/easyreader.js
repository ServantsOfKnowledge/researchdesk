// "Read": the simplest way to read a book here. One page of its text at a time, big and calm, with
// the reader's own size, font, theme and width kept on their device; arrows, swipes and a slider to
// turn pages; the contents to jump by; full screen with the screen kept awake; and the page they were
// on remembered, so "Continue reading" opens it. It uses the same page text as Page & text (api.page).
(function () {
	const __ = window.rdT || ((s) => s);
	const $ = (sel, root) => (root || document).querySelector(sel);
	const esc = (s) =>
		String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
	const store = {
		get(key, fallback) {
			try {
				return JSON.parse(localStorage.getItem(key)) ?? fallback;
			} catch (e) {
				return fallback;
			}
		},
		set(key, value) {
			try {
				localStorage.setItem(key, JSON.stringify(value));
			} catch (e) {
				/* private window: the choice just is not kept */
			}
		},
	};
	const DEFAULTS = { size: 1.2, font: "serif", theme: "light", width: "normal", leading: "normal" };
	const SIZE = [0.9, 2.4];

	let pane, itemId, prefs = { ...DEFAULTS, ...store.get("rd:easy", {}) }, state = { leaf: 0, last: 0 }, lock = null;

	const active = () => pane && !pane.classList.contains("is-hidden");

	// Page text to paragraphs. OCR breaks every printed line: a blank line is a paragraph; with none,
	// a short line that ends a sentence is (the last line of a paragraph is the short one).
	function paragraphs(text) {
		const blocks = text.split(/\n\s*\n/);
		if (blocks.length === 1) {
			const lines = text.split("\n").map((l) => l.trim()).filter(Boolean);
			const longest = Math.max(0, ...lines.map((l) => l.length));
			const out = [];
			let cur = [];
			lines.forEach((l) => {
				cur.push(l);
				if (l.length < longest * 0.7 && /[.!?।॥:"”’)]$/.test(l)) out.push(cur.join(" ")), (cur = []);
			});
			if (cur.length) out.push(cur.join(" "));
			return out;
		}
		return blocks.map((b) => b.replace(/\s*\n\s*/g, " ").trim()).filter(Boolean);
	}

	function apply() {
		pane.dataset.theme = prefs.theme;
		pane.dataset.font = prefs.font;
		pane.dataset.width = prefs.width;
		pane.dataset.leading = prefs.leading;
		pane.style.setProperty("--easy-size", `${prefs.size}rem`);
		pane.querySelectorAll("[data-pref]").forEach((b) => {
			const on = String(prefs[b.dataset.pref]) === b.dataset.value;
			b.setAttribute("aria-pressed", on ? "true" : "false");
		});
		store.set("rd:easy", prefs);
	}

	function position(leaf) {
		store.set(`rd:pos:${itemId}`, { leaf, at: Date.now() });
	}

	async function go(leaf) {
		const r = await fetch(`/api/method/sok_resdesk.api.page?${new URLSearchParams({ item_id: itemId, leaf: Math.max(0, Number(leaf) || 0) })}`, {
			headers: { Accept: "application/json" },
		}).then((x) => x.json());
		const d = r && r.message;
		const page = $("#rd-easy-page");
		if (!d || d.login_needed) {
			page.innerHTML = `<p class="rd-muted">${esc(__("Log in to read this book."))}</p>`;
			return;
		}
		state = { leaf: d.leaf, last: d.last };
		const paras = paragraphs(d.text || "");
		page.innerHTML = paras.length
			? paras.map((p) => `<p>${esc(p)}</p>`).join("")
			: `<p class="rd-muted">${esc(d.has_text ? __("No text on this page.") : __("No text for this book yet."))}</p>`;
		const range = $("#rd-easy-range");
		range.max = d.last + 1;
		range.value = d.leaf + 1;
		$("#rd-easy-where").textContent = __("Page {0} of {1}", [d.label || d.leaf + 1, d.last + 1]);
		$("#rd-easy-prev").disabled = d.leaf <= 0;
		$("#rd-easy-next").disabled = d.leaf >= d.last;
		pane.scrollTop = 0;
		if (!document.fullscreenElement) page.scrollIntoView({ block: "start" });
		position(d.leaf);
		const url = new URL(location.href);
		url.searchParams.set("page", d.leaf);
		url.searchParams.set("view", "easy");
		history.replaceState(null, "", url);
	}

	async function keepAwake(on) {
		try {
			if (on && "wakeLock" in navigator && !lock) {
				lock = await navigator.wakeLock.request("screen");
				lock.addEventListener("release", () => (lock = null));
			} else if (!on && lock) {
				lock.release();
				lock = null;
			}
		} catch (e) {
			/* the browser may refuse: reading goes on */
		}
	}

	function panel(name) {
		["settings", "contents"].forEach((n) => {
			const box = $(`#rd-easy-${n}`);
			if (!box) return;
			const open = n === name && box.hidden;
			box.hidden = !open;
			const btn = $(`[data-easy="${n}"]`);
			if (btn) btn.setAttribute("aria-expanded", open ? "true" : "false");
		});
	}

	function continueLink() {
		const link = $("#rd-continue");
		const saved = store.get(`rd:pos:${itemId}`, null);
		if (!link || !saved || !(saved.leaf > 0)) return;
		link.textContent = __("Continue reading (page {0})", [saved.leaf + 1]);
		link.hidden = false;
		link.addEventListener("click", (e) => {
			e.preventDefault();
			document.querySelector('.rd-view[data-view="easy"]')?.click();
			go(saved.leaf);
			$("#rd-reader").scrollIntoView({ behavior: "smooth", block: "start" });
		});
	}

	function init() {
		pane = $("#rd-easy");
		if (!pane) return;
		itemId = $("#rd-item").dataset.item;
		state.leaf = Number(pane.dataset.start) || 0;
		apply();
		continueLink();

		pane.addEventListener("click", (e) => {
			const pref = e.target.closest("[data-pref]");
			if (pref) {
				const key = pref.dataset.pref;
				prefs[key] = key === "size" ? prefs.size : pref.dataset.value;
				if (key === "size") {
					const next = Math.round((prefs.size + Number(pref.dataset.value)) * 10) / 10;
					prefs.size = Math.min(SIZE[1], Math.max(SIZE[0], next));
				}
				return apply();
			}
			const step = e.target.closest("[data-easy-step]");
			if (step) return go(state.leaf + Number(step.dataset.easyStep));
			const to = e.target.closest("[data-easy-leaf]");
			if (to) return panel(null), go(Number(to.dataset.easyLeaf));
			const act = e.target.closest("[data-easy]");
			if (!act) return;
			if (act.dataset.easy === "full") {
				document.fullscreenElement ? document.exitFullscreen() : pane.requestFullscreen && pane.requestFullscreen();
			} else if (act.dataset.easy === "image") {
				// the page image and its text side by side, at this page
				window.RDPages && window.RDPages.setView("text");
				window.RDPages && window.RDPages.go(state.leaf);
			} else panel(act.dataset.easy);
		});
		$("#rd-easy-range").addEventListener("change", (e) => go(Number(e.target.value) - 1));
		document.addEventListener("keydown", (e) => {
			if (!active() || e.target.closest("input, textarea, select, [contenteditable]") || e.altKey || e.ctrlKey || e.metaKey) return;
			if (e.key === "ArrowRight" || e.key === "PageDown") go(state.leaf + 1), e.preventDefault();
			if (e.key === "ArrowLeft" || e.key === "PageUp") go(state.leaf - 1), e.preventDefault();
			if (e.key === "Escape") panel(null);
		});
		// a swipe turns the page (a long, mostly sideways move)
		let from = null;
		const text = $("#rd-easy-page");
		text.addEventListener("touchstart", (e) => (from = e.touches.length === 1 ? e.touches[0] : null), { passive: true });
		text.addEventListener("touchend", (e) => {
			if (!from) return;
			const t = e.changedTouches[0];
			const dx = t.clientX - from.clientX, dy = t.clientY - from.clientY;
			from = null;
			if (Math.abs(dx) > 70 && Math.abs(dy) < 40) go(state.leaf + (dx < 0 ? 1 : -1));
		});
		document.addEventListener("rd-view", (e) => {
			const on = e.detail.view === "easy";
			keepAwake(on);
			if (on) go(state.leaf);
		});
		document.addEventListener("visibilitychange", () => document.visibilityState === "visible" && active() && keepAwake(true));
		// Page & text remembers its page too, so "Continue reading" works from either
		document.addEventListener("rd-page-shown", (e) => !active() && e.detail && position(e.detail.leaf));
		if (active()) keepAwake(true), go(state.leaf);
	}

	document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", init) : init();
})();
