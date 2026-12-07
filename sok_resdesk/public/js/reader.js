// Research Desk page reader ("Page & text" on the book page): each page image with its text,
// page links and page citations. It sits next to the book reader (archive.org's), which stays
// as it was: readers switch between the two, and each opens the other at the same page.
(function () {
	const __ = window.rdT || ((s) => s);
	const $ = (sel, root) => (root || document).querySelector(sel);
	const esc = (s) =>
		String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
	const api = (method, args) =>
		fetch(`/api/method/sok_resdesk.api.${method}?${new URLSearchParams(args)}`, { headers: { Accept: "application/json" } })
			.then((r) => r.json())
			.then((b) => b.message);

	let pane, itemId, state = { leaf: 0, last: 0, label: "", q: "", shown: false }, cites = {};

	function active() {
		return pane && !pane.classList.contains("is-hidden");
	}

	function setView(view, push) {
		document.querySelectorAll(".rd-view").forEach((b) => {
			const on = b.dataset.view === view;
			b.classList.toggle("is-active", on);
			b.setAttribute("aria-selected", on ? "true" : "false");
		});
		document.querySelectorAll(".rd-view-pane").forEach((p) => p.classList.toggle("is-hidden", p.dataset.pane !== view));
		if (view === "text") go(state.leaf, state.q, push);
		else remember(null);
		document.dispatchEvent(new CustomEvent("rd-view", { detail: { view } })); // easyreader.js
	}

	// the address bar always says where the reader is, so it can be bookmarked or shared
	function remember(leaf) {
		const url = new URL(location.href);
		if (leaf == null) {
			url.searchParams.delete("view");
		} else {
			url.searchParams.set("page", leaf);
			url.searchParams.set("view", "text");
		}
		history.replaceState(null, "", url);
	}

	// mark `terms` (the server's list: what was typed and its other spellings) in the page text
	function highlight(text, terms) {
		const found = [...new Set(terms || [])].filter((t) => t.length > 1).sort((x, y) => y.length - x.length);
		if (!found.length) return esc(text);
		const re = new RegExp(found.map((t) => t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/\s+/g, "\\s+")).join("|"), "giu");
		let out = "", last = 0;
		for (const m of text.matchAll(re)) {
			out += `${esc(text.slice(last, m.index))}<mark>${esc(m[0])}</mark>`;
			last = m.index + m[0].length;
		}
		return out + esc(text.slice(last));
	}

	async function go(leaf, q, push) {
		state.q = q ?? state.q;
		const d = await api("page", { item_id: itemId, leaf: Math.max(0, Number(leaf) || 0), q: state.q || "" });
		if (!d) return;
		if (d.login_needed) {
			$("#rd-pages-text").innerHTML = `<p class="rd-muted">${esc(__("Log in to read this book."))}</p>`;
			return;
		}
		state = { ...state, leaf: d.leaf, last: d.last, label: d.label, shown: true };
		cites = {};
		$("#rd-pages-n").value = d.leaf + 1;
		$("#rd-pages-n").max = d.last + 1;
		$("#rd-pages-of").textContent = __("of {0}", [d.last + 1]);
		$("#rd-pages-label").textContent = d.label ? (/^\d/.test(d.label) ? `p. ${d.label}` : d.label) : "";
		const wiki = $("#rd-wiki-page");
		if (wiki) {
			// Wikisource's own page for this scan page (Page:<scan>/<n>), to read or edit there
			const scan = wiki.dataset.index.replace(/^[^:]*:/, "");
			wiki.href = `https://${wiki.dataset.site}/wiki/Page:${encodeURIComponent(scan.replace(/ /g, "_")).replace(/%2F/g, "/")}/${d.leaf + 1}?action=edit`;
		}
		const fig = $("#rd-pages-image");
		if (d.image) {
			fig.innerHTML = `<img src="${esc(d.image)}" alt="${esc(__("Page image {0}", [d.leaf + 1]))}" loading="eager">`;
			// the page whole, to look at closely (zoom.js)
			fig.insertAdjacentHTML("beforeend", `<button type="button" class="rd-btn rd-btn--plain rd-zoom-open" data-zoom="${esc(d.image.replace(/&width=\d+/, ""))}" data-alt="${esc(__("Page image {0}", [d.leaf + 1]))}">${esc(__("Zoom"))}</button>`);
			// archive.org can be slow: say so, so the wait is not mistaken for a broken page (text is already shown)
			const img = $("img", fig);
			const slow = setTimeout(() => {
				if (img.complete || !fig.contains(img)) return;
				fig.insertAdjacentHTML("afterbegin", `<p class="rd-muted rd-slow" role="status">${esc(__("The page image is slow to arrive from archive.org. The text is already here."))}</p>`);
			}, 5000);
			const clear = () => {
				clearTimeout(slow);
				fig.querySelector(".rd-slow")?.remove();
			};
			img.addEventListener("load", clear);
			img.addEventListener("error", () => {
				clearTimeout(slow);
				fig.innerHTML = `<p class="rd-muted">${esc(__("This page image isn't available here."))} <a href="#" data-to-book>${esc(__("Open it in the book reader"))}</a></p>`;
			});
			// the next one, ready (archive.org's …/n12.jpg, or a page drawn here: …&leaf=12)
			if (d.leaf < d.last) {
				new Image().src = d.image
					.replace(/n\d+\.jpg$/, `n${d.leaf + 1}.jpg`)
					.replace(/([?&]leaf=)\d+/, `$1${d.leaf + 1}`);
			}
		} else if (d.pdf) {
			fig.innerHTML = `<p class="rd-muted"><a href="${esc(d.pdf)}#page=${d.leaf + 1}" target="_blank" rel="noopener">${esc(__("See this page in the PDF"))}</a></p>`;
		} else {
			fig.innerHTML = "";
		}
		$("#rd-pages-text").innerHTML = d.text
			? highlight(d.text, d.terms)
			: `<p class="rd-muted">${esc(d.has_text ? __("No text on this page.") : __("No text for this book yet."))}</p>`;
		const mark = $("#rd-pages-text mark");
		if (mark) mark.scrollIntoView({ block: "center", behavior: "smooth" });
		else $("#rd-pages-text").scrollTop = 0;
		// annotate.js draws the page's notes over this
		document.dispatchEvent(new CustomEvent("rd-page-shown", { detail: { ...d, text: d.text || "", q: state.q } }));
		if (active()) remember(d.leaf);
		if (push) pane.scrollIntoView({ behavior: "smooth", block: "start" });
	}

	async function citation() {
		if (!cites.formats) cites = await api("cite_page", { item_id: itemId, leaf: state.leaf, label: state.label });
		return cites;
	}

	async function copy(text, btn) {
		const was = btn.textContent;
		try {
			await navigator.clipboard.writeText(text);
			btn.textContent = __("Copied ✓");
		} catch (e) {
			prompt(__("Copy:"), text);
		}
		setTimeout(() => (btn.textContent = was), 1500);
	}

	function toBook(leaf) {
		const frame = $("#rd-reader-frame");
		setView("book");
		if (!frame) return;
		const root = $("#rd-item");
		frame.src =
			root.dataset.reader === "pdf"
				? `${root.dataset.pdf}#page=${Number(leaf) + 1}`
				: `https://archive.org/embed/${encodeURIComponent(root.dataset.item)}#page/n${leaf}/mode/1up`;
	}

	function init() {
		pane = $("#rd-pages");
		if (!pane) return;
		itemId = $("#rd-item").dataset.item;
		state.leaf = Number(pane.dataset.start) || 0;
		state.q = new URLSearchParams(location.search).get("q") || "";

		document.querySelectorAll(".rd-view").forEach((b) =>
			b.addEventListener("click", () => {
				setView(b.dataset.view);
				window.rdTrack && rdTrack("Reader opened", { reader: { text: "Page & text", easy: "Read" }[b.dataset.view] || "Book reader" });
			})
		);
		pane.addEventListener("click", (e) => {
			const step = e.target.closest("[data-step]");
			if (step) go(state.leaf + Number(step.dataset.step));
			if (e.target.closest("[data-to-book]")) {
				e.preventDefault();
				toBook(state.leaf);
			}
		});
		$("#rd-pages-n").addEventListener("change", (e) => go(Number(e.target.value) - 1));
		$("#rd-pages-link").addEventListener("click", async (e) => copy((await citation()).url, e.target));
		$("#rd-pages-book").addEventListener("click", () => toBook(state.leaf));
		document.addEventListener("keydown", (e) => {
			if (!active() || e.target.closest("input, textarea, select, [contenteditable]")) return;
			if (e.key === "ArrowRight") go(state.leaf + 1);
			if (e.key === "ArrowLeft") go(state.leaf - 1);
		});
		if (active()) go(state.leaf);
	}

	// search inside the book (item.js) opens its hits here while this reader is showing
	// the Cite window (item.js) cites the page showing here
	window.RDPages = { active, setView, go: (leaf, q) => go(leaf, q, true), state: () => ({ ...state }), esc, citation };
	document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", init) : init();
})();
