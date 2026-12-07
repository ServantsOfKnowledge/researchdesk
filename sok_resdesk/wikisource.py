"""Books from Wikisource: an Ingest Profile whose source is *Wikisource*.

The profile names a Wikisource (kn.wikisource.org…) and a category of Index pages and/or a list
of them. Each Index page is a book: its details become the catalogue record, and the text of
its pages (``core/wikisource.py``) becomes the book's page text, taken page by page at the
proofreading level the profile asks for (any text, proofread, or validated). The scan stays on
Wikisource (Wikimedia Commons): page images are drawn there, and the book page links to the
Index and to the scan. The text is CC BY-SA 4.0, and the record says so.

Books are fetched again on every run (the wiki's pages are read in bulk, and an unchanged book
is left as it is); *Refresh Items Already in Catalogue* forces them all.
"""

from __future__ import annotations

import hashlib

import frappe
from frappe import _
from frappe.utils import cint

from sok_resdesk import features
from sok_resdesk.catalogue import item_to_record, upsert_item
from sok_resdesk.core import wikisource as ws
from sok_resdesk.core.normalize import normalize_ia_item

SOURCE = "Wikisource"


def client(profile) -> ws.WikiClient:
	return ws.WikiClient(profile.wiki_site or "")


def _title(raw: str) -> str:
	"""`Name.pdf` or `Index:Name.pdf` (or the wiki's own word for Index) → `Index:Name.pdf`."""
	raw = raw.strip()
	return raw if ":" in raw else f"Index:{raw}"


def index_titles(profile, limit: int = 0) -> list[str]:
	"""The Index pages the profile names: its list, then its category's, once each."""
	out = [_title(t) for t in (profile.wiki_indexes or "").splitlines() if t.strip()]
	if cint(profile.get("wiki_all")):
		wiki = client(profile)
		index_ns, _page_ns = wiki.namespaces()
		for title in wiki.all_indexes(index_ns):
			out.append(title)
			if limit and len(out) >= limit:
				break
	category = (profile.wiki_category or "").strip()
	if category and not (limit and len(out) >= limit):
		wiki = client(profile)
		index_ns, _page_ns = wiki.namespaces()
		for title in wiki.indexes_in_category(
			category, index_ns, 3 if cint(profile.get("wiki_subcategories")) else 0
		):
			out.append(title)
			if limit and len(out) >= limit:
				break
	return list(dict.fromkeys(out))[: limit or None]


@frappe.whitelist()
@features.needs("repositories")
def check(profile: str) -> dict:
	"""Ingest Profile → Check Wikisource: how many Index pages, and a sample book's details."""
	doc = frappe.get_doc("RD Ingest Profile", profile)
	doc.check_permission("read")
	try:
		titles = index_titles(doc)
		sample = None
		if titles:
			wiki = client(doc)
			fields = ws.parse_index(wiki.wikitext(titles[0]))
			sample = {
				"index": titles[0],
				"item_id": ws.item_id_for(doc.wiki_site, titles[0]),
				"title": fields.get("title") or ws.filename_of(titles[0]),
				"author": fields.get("author", ""),
				"year": fields.get("year", ""),
				"pages": wiki.file_pages(ws.filename_of(titles[0])),
			}
	except ws.WikiError as e:
		frappe.throw(_("The Wikisource did not answer as expected: {0}").format(str(e)[:300]))
	return {"books": len(titles), "sample": sample}


SYNC_DAYS = 25  # the wiki keeps recent changes for about a month: a longer gap reads everything


def _only_changed(profile, titles: list[str], log) -> list[str]:
	"""With *Read Only Books Changed Since the Last Run*: the books whose Index or Pages changed on the
	wiki since the last run, and any not yet in the catalogue; everything when the last run is too
	long ago or there was none. Also tells proofreaders their pages changed there."""
	from datetime import UTC, datetime, timedelta

	now = datetime.now(UTC).replace(tzinfo=None)
	since = profile.get("wiki_synced_until")
	since = frappe.utils.get_datetime(since) if since else None
	# changes made while this run lists the books are caught by the next one
	frappe.db.set_value(
		"RD Ingest Profile",
		profile.name,
		"wiki_synced_until",
		now - timedelta(minutes=5),
		update_modified=False,
	)
	if not since or now - since > timedelta(days=SYNC_DAYS):
		log("No recent enough earlier run: reading every book")
		return titles
	wiki = client(profile)
	index_ns, page_ns = wiki.namespaces()
	changes = ws.changes_by_book(
		wiki.recent_changes(since.strftime("%Y-%m-%dT%H:%M:%SZ"), index_ns, page_ns), index_ns, page_ns
	)
	keep = [
		t
		for t in titles
		if ws.filename_of(t) in changes
		or not frappe.db.exists("RD Item", ws.item_id_for(profile.wiki_site, t))
	]
	log(
		f"{len(changes):,} books changed on {profile.wiki_site} since {since:%Y-%m-%d %H:%M} UTC; reading {len(keep):,}"
	)
	_tell_proofreaders(profile.wiki_site, changes)
	return keep


def _tell_proofreaders(site: str, changes: dict) -> None:
	"""A Desk alert to each person who proofread or validated a page here that someone else has since
	changed on the wiki (their own edits there, sending it back, do not count)."""
	from sok_resdesk import pagetext

	for name, rows in changes.items():
		item_id = ws.item_id_for(site, f"Index:{name}")
		if not frappe.db.exists("RD Item", item_id):
			continue
		by_leaf: dict = {}
		for r in rows:
			if r["leaf"] is not None:
				by_leaf.setdefault(r["leaf"], []).append(r["user"])
		if not by_leaf:
			continue
		current = pagetext.current(item_id)
		per_user: dict = {}
		for leaf, editors in by_leaf.items():
			v = current.get(leaf)
			if not v:
				continue
			who = frappe.db.get_value(pagetext.DT, v.name, ["proofread_by", "validated_by"], as_dict=True)
			for user in {who.proofread_by, who.validated_by} - {None, ""}:
				theirs = frappe.db.get_value("RD Wikimedia Account", user, "wikimedia_user")
				if all(e == theirs for e in editors):
					continue
				per_user.setdefault(user, set()).add(leaf + 1)
		title = frappe.db.get_value("RD Item", item_id, "title") or name
		for user, pages in per_user.items():
			listed = ", ".join(str(n) for n in sorted(pages)[:12]) + ("…" if len(pages) > 12 else "")
			try:
				frappe.get_doc(
					{
						"doctype": "Notification Log",
						"for_user": user,
						"type": "Alert",
						"document_type": "RD Item",
						"document_name": item_id,
						"subject": _(
							"{0}: pages {1} changed on {2} after you proofread them here. Refresh the book and look before sending."
						).format(title, listed, site),
					}
				).insert(ignore_permissions=True)
			except Exception:
				frappe.log_error("Research Desk: Wikisource change notification not sent")


def plan(run_name: str, profile, limit: int, log) -> list[list]:
	"""The books to do: [[item_id, Index title], …] for the batches."""
	log(
		f"Listing the Index pages of {profile.wiki_site}"
		+ (" (every Index page)" if cint(profile.get("wiki_all")) else "")
		+ (f" in {profile.wiki_category}" if profile.wiki_category else "")
	)
	titles = index_titles(profile, limit)
	if cint(profile.get("wiki_incremental")):
		titles = _only_changed(profile, titles, log)
	log(f"{len(titles):,} books to catalogue")
	return [[ws.item_id_for(profile.wiki_site, t), t] for t in titles]


def pages_of(
	wiki: ws.WikiClient, index_title: str, level: int, labels: list[str] | None = None
) -> tuple[list[dict], bool, int, dict]:
	"""(page texts at or above `level`, whether they are all proofread, scan pages seen, and every
	page's level on the wiki {leaf: 0–4}; a page with no text is 0)."""
	filename = ws.filename_of(index_title)
	_index_ns, page_ns = wiki.namespaces()
	pages, seen, checked, levels = [], 0, True, {}
	for p in wiki.pages(filename, page_ns):
		seen = max(seen, p["leaf"] + 1)
		levels[p["leaf"]] = p["quality"] if p["text"].strip() else 0
		if p["quality"] < level or not p["text"].strip():
			continue
		label = labels[p["leaf"]] if labels and p["leaf"] < len(labels) else str(p["leaf"] + 1)
		pages.append({"leaf": p["leaf"], "text": p["text"], "label": label})
		checked = checked and p["quality"] >= 3
	return pages, checked and bool(pages), seen, levels


def _progress_fields(levels: str) -> dict:
	"""wiki_percent and wiki_todo of the book (None when its levels are not known): what the Items list
	filters and sorts on to find the books that most need proofreading."""
	if not levels:
		return {"wiki_percent": None, "wiki_todo": None}
	p = ws.progress(levels)
	return {"wiki_percent": p["percent"], "wiki_todo": p["no_text"] + p["not_proofread"] + p["problematic"]}


def _link_authors(wiki: ws.WikiClient, index_wikitext: str, item_name: str) -> None:
	"""A book's authors linked to Wikisource Author pages in its Index become *proposed* matches to the
	Wikidata item of that Author page, for a person to confirm in Authorities. An author who already has
	a Wikidata item, or was judged to have none, is left alone."""
	links = ws.author_links(index_wikitext)
	if not links:
		return
	rows = frappe.get_all(
		"RD Item Creator", filters={"parent": item_name}, fields=["creator", "name_as_given"]
	)
	for row in rows:
		page = links.get(row.name_as_given) or links.get(row.creator)
		if not page:
			continue
		have = frappe.db.get_value("RD Creator", row.creator, ["wikidata_id", "match_status"], as_dict=True)
		if not have or have.wikidata_id or have.match_status:
			continue
		try:
			qid = wiki.wikidata_item(f"Author:{page}")
		except ws.WikiError:
			continue
		if qid:
			frappe.db.set_value(
				"RD Creator",
				row.creator,
				{
					"wikidata_id": qid,
					"match_status": "Proposed",
					"authority_description": f"{wiki.site}: Author:{page}"[:140],
				},
				update_modified=False,
			)


def ingest_one(entry: list, profile, fetch_text: bool, force: bool = False, buffer=None) -> tuple[str, int]:
	"""Catalogue one book (and its page text). Returns (outcome, pages indexed)."""
	from sok_resdesk.ingest import PAGE_ORDER, cache_enabled, write_cached_pages
	from sok_resdesk.search import SearchError, index_record

	item_id, index_title = entry[0], entry[1]
	site = profile.wiki_site
	wiki = client(profile)
	filename = ws.filename_of(index_title)
	try:
		wikitext = wiki.wikitext(index_title)
		scan_pages = wiki.file_pages(filename)
		level = ws.MIN_LEVEL.get(profile.wiki_quality or "Proofread", 3)
		pages, proofread, seen, seen_levels = (
			pages_of(wiki, index_title, level, ws.pagelist_labels(wikitext, scan_pages))
			if fetch_text
			else ([], False, 0, {})
		)
	except ws.WikiError as e:
		raise RuntimeError(str(e)) from e
	levels = ws.levels_string(seen_levels, scan_pages or seen) if fetch_text else ""
	digest = hashlib.sha1(  # noqa: S324 (a change detector, not a secret)
		(wikitext + "|" + levels + "|" + "|".join(f"{p['leaf']}:{p['text']}" for p in pages)).encode()
	).hexdigest()[:20]
	signature = f"{digest}|{level}|{int(bool(fetch_text))}"
	existing = frappe.db.get_value("RD Item", item_id, ["source_signature"], as_dict=True)
	if existing and not force and existing.source_signature == signature:
		return "unchanged", 0

	fields = ws.parse_index(wikitext)
	meta = ws.meta(
		fields, site=site, index_title=index_title, pages=scan_pages or seen, scan=ws.file_url(site, filename)
	)
	record = normalize_ia_item(item_id, meta, [])
	text_source = ("Wikisource (proofread)" if proofread else "Wikisource") if pages else ""
	record.update(
		{
			"source": SOURCE,
			"on_archive_org": False,
			"access_status": "Open",
			"source_url": ws.index_url(site, index_title),
			"thumbnail_url": ws.image_url(site, filename, 0, 300),
			"ark": "",
			"remote_pdf": ws.file_url(site, filename),
			"wiki_site": site,
			"wiki_index": index_title,
			"wiki_levels": levels,
			**_progress_fields(levels),
			"page_count": scan_pages or seen or record.get("page_count") or 0,
			"has_page_text": bool(pages),
			"has_fulltext": bool(pages),
			"text_source": text_source,
			"source_signature": signature,
		}
	)
	name, created = upsert_item(
		record, raw={"wikisource": {"index": index_title, "fields": fields}}, profile=profile.name
	)
	_link_authors(wiki, wikitext, name)
	if pages and cache_enabled():
		write_cached_pages(item_id, pages)
	if pages:
		frappe.db.set_value("RD Item", name, "page_order", PAGE_ORDER, update_modified=False)
	try:
		from sok_resdesk.pagetext import apply

		record = item_to_record(frappe.get_doc("RD Item", name))
		pages = apply(item_id, pages)
		if buffer is not None:
			return ("created" if created else "updated"), buffer.add(
				record, pages, replace_pages=not created, if_changed=True
			)
		count = index_record(record, pages, replace_pages=not created)
	except SearchError as e:
		frappe.log_error("Research Desk: indexing failed", f"{item_id}: {e}")
		count = 0
	return ("created" if created else "updated"), count


def source_pages(item_id: str) -> list[dict]:
	"""A Wikisource book's page text when the local cache doesn't have it: read it again."""
	row = frappe.db.get_value("RD Item", item_id, ["wiki_site", "wiki_index", "ingest_profile"], as_dict=True)
	if not row or not row.wiki_site or not row.wiki_index:
		return []
	quality = (
		frappe.db.get_value("RD Ingest Profile", row.ingest_profile, "wiki_quality")
		if row.ingest_profile
		else ""
	)
	try:
		pages, _proofread, _seen, _levels = pages_of(
			ws.WikiClient(row.wiki_site), row.wiki_index, ws.MIN_LEVEL.get(quality or "Proofread", 3)
		)
	except ws.WikiError:
		return []
	return pages


def refresh(doc) -> None:
	"""Item → Refresh: read this one book again from its Wikisource."""
	if not doc.wiki_index or not doc.ingest_profile:
		frappe.throw(_("This book's Wikisource page is not known."))
	profile = frappe.get_doc("RD Ingest Profile", doc.ingest_profile)
	ingest_one([doc.name, doc.wiki_index], profile, fetch_text=True, force=True)


def page_image_url(record: dict, leaf: int, width: int = ws.PAGE_WIDTH) -> str:
	"""A page of a Wikisource book as an image (the wiki draws it from the scan)."""
	if not record.get("wiki_site") or not record.get("wiki_index"):
		return ""
	return ws.image_url(record["wiki_site"], ws.filename_of(record["wiki_index"]), cint(leaf), width)


# -- giving corrections back (0.50) -----------------------------------------------------------------------

SEND_LICENCES = ("CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0")  # text Wikisource can take (it is CC BY-SA 4.0)
SEND_MAX = 25  # pages in one go: each is a real edit on the wiki, so it goes slowly and in view
SEND_PAUSE = 1.5  # seconds between edits


def _page_title(index_title: str, leaf: int, page_ns: str = "Page") -> str:
	return f"{page_ns}:{ws.filename_of(index_title)}/{int(leaf) + 1}"


def _my_book(item: str):
	from sok_resdesk import wikimedia

	frappe.only_for(wikimedia.WORKERS)
	row = frappe.db.get_value(
		"RD Item", item, ["wiki_site", "wiki_index", "item_id", "page_count"], as_dict=True
	)
	if not row or not row.wiki_site or not row.wiki_index:
		frappe.throw(_("This book does not come from a Wikisource."))
	return row


def send_licence_problem() -> str:
	"""'' when the library's text licence lets its corrections go to Wikisource, else why not."""
	chosen = (frappe.db.get_single_value("RD Settings", "ground_truth_licence") or "").strip()
	if chosen in SEND_LICENCES:
		return ""
	return _(
		"Wikisource's text is CC BY-SA 4.0, so only text this library shares under CC0, CC-BY or "
		"CC-BY-SA can go back. Choose the licence in Settings (Ground truth licence) first."
	)


def _plan_pages(row, client, me: str, fill: bool = False) -> list[dict]:
	"""What this person could send for the book, checked against the pages as they are on the wiki now.
	Only the person's own work: a page they proofread (to *proofread*) or validated (to *validated*).
	With `fill`, also the book's text for pages that are empty or missing on the wiki (to *not proofread*,
	or *proofread* when this person proofread it here): the way a book taken from Wikisource, completed
	here with OCR, goes back."""
	from sok_resdesk import pagetext

	mine = {
		leaf: v
		for leaf, v in pagetext.current(row.item_id).items()
		if v.status in pagetext.HUMAN
		and frappe.db.get_value(pagetext.DT, v.name, ["proofread_by", "validated_by"])
	}
	current = pagetext.current(row.item_id)
	fillable = (
		{
			leaf: v
			for leaf, v in current.items()
			if leaf not in mine
			and (v.text or "").strip()
			and (not row.page_count or leaf < cint(row.page_count))
		}
		if fill
		else {}
	)
	if not mine and not fillable:
		return []
	titles = {leaf: _page_title(row.wiki_index, leaf, "Page") for leaf in {*mine, *fillable}}
	live = ws.revisions(client, list(titles.values()))
	out = []
	for leaf in sorted(fillable):
		v, title = fillable[leaf], titles[leaf]
		entry = {"leaf": leaf, "page": title, "label": v.page_label or str(leaf + 1), "kind": "", "skip": ""}
		out.append(entry)
		by_me = frappe.db.get_value(pagetext.DT, v.name, "proofread_by") == frappe.session.user
		level = 3 if v.status in pagetext.HUMAN and by_me else 1
		page = live.get(title)
		if not page:
			entry.update({"kind": "create", "revid": 0, "from_level": 0, "to_level": level})
		elif ws.parse_page(page["content"])["text"].strip():
			entry["skip"] = _("It already has text on Wikisource; that is not overwritten from here.")
			continue
		elif not ws.split_page(page["content"]):
			entry["skip"] = _("The page has an unusual layout, so it is left alone.")
			continue
		else:
			entry.update({"kind": "fill", "revid": page["revid"], "from_level": 0, "to_level": level})
		entry["diff"] = ws.diff_lines("", v.text)
	for leaf in sorted(mine):
		v, title = mine[leaf], titles[leaf]
		entry = {"leaf": leaf, "page": title, "label": v.page_label or str(leaf + 1), "kind": "", "skip": ""}
		out.append(entry)
		who = frappe.db.get_value(pagetext.DT, v.name, ["proofread_by", "validated_by"], as_dict=True)
		i_proofread = who.proofread_by == frappe.session.user
		i_validated = v.status == "Validated" and who.validated_by == frappe.session.user
		if not (i_proofread or i_validated):
			entry["skip"] = _("Done by someone else: they can send it from their own account.")
			continue
		page = live.get(title)
		if not page:
			entry["skip"] = _("This page does not exist on Wikisource (pages are never created from here).")
			continue
		parts = ws.split_page(page["content"])
		if not parts:
			entry["skip"] = _("The page has an unusual layout, so it is left alone.")
			continue
		head, body, foot = parts
		wiki = ws.parse_page(page["content"])
		unchanged = ws.same_text(v.text, wiki["text"])
		entry.update({"revid": page["revid"], "from_level": wiki["quality"]})
		if wiki["quality"] >= 4:
			entry["skip"] = _("Already validated on Wikisource.")
		elif wiki["quality"] == 3:
			if not (i_validated and unchanged):
				entry["skip"] = _(
					"Already proofread on Wikisource; what is there is not overwritten from here."
				)
			elif wiki["user"] == me:
				entry["skip"] = _("You proofread this page there: another person has to validate it.")
			else:
				entry.update({"kind": "validated", "to_level": 4, "diff": []})
		elif not i_proofread:
			entry["skip"] = _("Validated here, but proofread by someone else: that person sends it first.")
		elif (
			not unchanged
			and not ws.markup_safe(body)
			and ws.merge_corrections(body, wiki["text"], v.text) is None
		):
			entry["skip"] = _(
				"The page has markup (templates, links, notes) that your corrections could not be fitted into safely: correct it on Wikisource."
			)
		else:
			entry.update(
				{
					"kind": "proofread",
					"to_level": 3,
					"diff": ws.diff_lines(wiki["text"], v.text) if not unchanged else [],
					"markup_kept": bool(not unchanged and not ws.markup_safe(body)),
				}
			)
	return out


@frappe.whitelist()
@features.needs("repositories")
def send_plan(item: str, fill=0) -> dict:
	"""Item → Send to Wikisource: what this person's own corrections would change there (and, with
	`fill`, the book's text for pages still empty or missing there)."""
	from sok_resdesk import wikimedia
	from sok_resdesk.core import wikimedia as wm

	row = _my_book(item)
	acc = frappe.db.get_value(wikimedia.DOCTYPE, frappe.session.user, "wikimedia_user")
	out = {
		"site": row.wiki_site,
		"index": row.wiki_index,
		"account": acc or "",
		"problem": send_licence_problem() or ("" if acc else _("Connect your own Wikimedia account first.")),
		"pages": [],
		"max": SEND_MAX,
		"bulk_max": BULK_MAX,
	}
	if out["problem"]:
		return out
	client = wm.WikimediaClient.for_site(row.wiki_site, wikimedia.need_account())
	try:
		out["pages"] = _plan_pages(row, client, acc, bool(cint(fill)))
	except wm.WikimediaError as e:
		frappe.throw(_("Wikisource did not answer as expected: {0}").format(str(e)[:300]))
	for entry in out["pages"]:
		entry["url"] = ws.index_url(row.wiki_site, entry["page"])  # the page itself, to look at or edit there
	return out


def _send_loop(row, client, me: str, plan: dict, asked: list, progress=None, stop=None) -> list[dict]:
	"""Send the asked pages ([{"leaf", "revid"}, …]) one at a time, as `plan` (what `_plan_pages` says is
	possible now) allows. `progress(done, total, result)` is told after each page; `stop()` can end it early.
	Returns what happened to each page."""
	import time

	from sok_resdesk.core import wikimedia as wm

	results = []
	for n, a in enumerate(asked):
		if stop and stop():
			break
		leaf = cint(a.get("leaf"))
		entry = plan.get(leaf)
		res = {"leaf": leaf, "page": entry["page"] if entry else "", "result": ""}
		results.append(res)
		if not entry or not entry.get("kind"):
			res["result"] = _("Skipped: ") + (entry["skip"] if entry else _("not one of your pages"))
		elif cint(a.get("revid")) != cint(entry["revid"]):
			res["result"] = _("Skipped: it changed on Wikisource after you reviewed it. Review it again.")
		else:
			if n:
				time.sleep(SEND_PAUSE)
			_send_one(row, client, me, entry, res, wm)
		if progress:
			progress(n + 1, len(asked), res)
	return results


def _send_one(row, client, me: str, entry: dict, res: dict, wm) -> None:
	leaf = entry["leaf"]
	mine = frappe.db.get_value("RD Page Text", {"item": row.item_id, "leaf": leaf, "is_current": 1}, "text")
	if entry["kind"] == "create":
		new, base = ws.new_page(mine, entry["to_level"], me), {"createonly": 1}
	else:
		page = ws.revisions(client, [entry["page"]])[entry["page"]]
		head, body, foot = ws.split_page(page["content"])
		# unchanged text keeps the page's own markup; corrections are fitted into it, or replace plain text
		if ws.same_text(mine, ws.plain(body)):
			text = body
		elif ws.markup_safe(body):
			text = mine
		else:
			text = ws.merge_corrections(body, ws.plain(body), mine)
			if text is None:
				res["result"] = _("Skipped: your corrections could not be fitted into the page's markup.")
				return
		new = ws.build_page(head, text, foot, entry["to_level"], me)
		base = {"baserevid": entry["revid"], "nocreate": 1}
	done = {"validated": "validated", "create": "created", "fill": "filled"}.get(entry["kind"], "proofread")
	try:
		client.post(
			action="edit",
			title=entry["page"],
			text=new,
			summary=(
				"Validated"
				if done == "validated"
				else "Text added (OCR, not yet proofread)"
				if entry["kind"] in ("create", "fill") and entry["to_level"] == 1
				else "Proofread"
			)
			+ " with SOK Research Desk",
			token=client.csrf(),
			**base,
		)
		res["result"] = done
	except wm.WikimediaError as e:
		res["result"] = (
			_("Not sent: it changed on Wikisource meanwhile.")
			if str(e).startswith("editconflict")
			else _("Not sent: {0}").format(str(e)[:200])
		)


SENT = ("proofread", "validated", "created", "filled")


def _note_sent(item: str, row, results: list[dict], me: str, user: str) -> None:
	from sok_resdesk import wikimedia

	wikimedia.touch(user)
	sent = [r for r in results if r["result"] in SENT]
	if sent:
		frappe.get_doc("RD Item", item).add_comment(
			"Info",
			_("{0} sent {1} page(s) to {2} as {3}.").format(user, len(sent), row.wiki_site, me),
		)


@frappe.whitelist(methods=["POST"])
@features.needs("repositories")
def send_pages(item: str, pages, fill=0) -> list[dict]:
	"""Send the reviewed pages: [{"leaf", "revid"}, …] (the revision each was reviewed against).
	A page changed on Wikisource since the review is not sent: the edit names the revision it is
	based on, so the wiki itself refuses it. Returns what happened to each."""
	import json

	from sok_resdesk import wikimedia
	from sok_resdesk.core import wikimedia as wm

	row = _my_book(item)
	if send_licence_problem():
		frappe.throw(send_licence_problem())
	asked = json.loads(pages) if isinstance(pages, str) else pages
	if not asked or len(asked) > SEND_MAX:
		frappe.throw(_("Choose between 1 and {0} pages to send at a time.").format(SEND_MAX))
	me = frappe.db.get_value(wikimedia.DOCTYPE, frappe.session.user, "wikimedia_user")
	client = wm.WikimediaClient.for_site(row.wiki_site, wikimedia.need_account())
	plan = {p["leaf"]: p for p in _plan_pages(row, client, me, bool(cint(fill)))}
	results = _send_loop(row, client, me, plan, asked)
	_note_sent(item, row, results, me, frappe.session.user)
	return results


# -- sending a whole book in the background (0.156) ---------------------------------------------------

BULK_MAX = 1000  # pages in one background send: a book is rarely more, and it takes ~25 minutes a thousand


def _state_key(item: str) -> str:
	return f"rd-wikisource-send:{item}"


@frappe.whitelist(methods=["POST"])
@features.needs("repositories")
def send_all(item: str, fill=0, confirmed=0) -> dict:
	"""Send every page this person could send (the plan's ready pages, up to BULK_MAX) in the background,
	one at a time with a pause, each against the revision just read: a page that changed meanwhile is
	refused by the wiki itself. Progress is in `send_state`; `cancel_send` stops it."""
	from sok_resdesk import wikimedia
	from sok_resdesk.core import wikimedia as wm

	if not cint(confirmed):
		frappe.throw(_("Confirm that you have looked at the pages to be sent."))
	row = _my_book(item)
	if send_licence_problem():
		frappe.throw(send_licence_problem())
	running = frappe.cache.get_value(_state_key(item))
	if running and running.get("state") in ("queued", "running"):
		frappe.throw(_("This book is already being sent."))
	me = frappe.db.get_value(wikimedia.DOCTYPE, frappe.session.user, "wikimedia_user")
	client = wm.WikimediaClient.for_site(row.wiki_site, wikimedia.need_account())
	try:
		plan = _plan_pages(row, client, me, bool(cint(fill)))
	except wm.WikimediaError as e:
		frappe.throw(_("Wikisource did not answer as expected: {0}").format(str(e)[:300]))
	ready = [p for p in plan if p.get("kind")][:BULK_MAX]
	if not ready:
		frappe.throw(_("Nothing of yours can be sent to Wikisource."))
	frappe.cache.set_value(
		_state_key(item),
		{"state": "queued", "done": 0, "total": len(ready), "counts": {}, "user": frappe.session.user},
		expires_in_sec=7 * 86400,
	)
	frappe.enqueue(
		"sok_resdesk.wikisource.send_all_job",
		queue="long",
		timeout=int(len(ready) * (SEND_PAUSE + 10)) + 600,
		enqueue_after_commit=True,
		item=item,
		user=frappe.session.user,
		fill=cint(fill),
		asked=[{"leaf": p["leaf"], "revid": p["revid"]} for p in ready],
	)
	return {"queued": len(ready), "left_out": len(plan) - len(ready)}


def send_all_job(item: str, user: str, fill: int, asked: list) -> None:
	"""The background half of `send_all`, as the person who asked."""
	from sok_resdesk import wikimedia
	from sok_resdesk.core import wikimedia as wm

	frappe.set_user(user)
	key = _state_key(item)
	state = {"state": "running", "done": 0, "total": len(asked), "counts": {}, "user": user}
	frappe.cache.set_value(key, state, expires_in_sec=7 * 86400)

	def progress(done, total, res):
		state.update(done=done, total=total, current=res.get("page", ""))
		kind = res["result"] if res["result"] in SENT else "not sent"
		state["counts"][kind] = state["counts"].get(kind, 0) + 1
		frappe.cache.set_value(key, state, expires_in_sec=7 * 86400)

	def stopped():
		return bool(frappe.cache.get_value(key + ":cancel"))

	results = []
	try:
		row = _my_book(item)
		me = frappe.db.get_value(wikimedia.DOCTYPE, user, "wikimedia_user")
		client = wm.WikimediaClient.for_site(row.wiki_site, wikimedia.need_account())
		plan = {p["leaf"]: p for p in _plan_pages(row, client, me, bool(fill))}
		results = _send_loop(row, client, me, plan, asked, progress, stopped)
		state["state"] = "cancelled" if stopped() else "done"
		_note_sent(item, row, results, me, user)
	except Exception as e:
		frappe.log_error(title="Research Desk: sending a book to Wikisource failed")
		state.update(state="failed", error=str(e)[:300])
	frappe.cache.delete_value(key + ":cancel")
	frappe.cache.set_value(key, state, expires_in_sec=7 * 86400)
	sent = sum(1 for r in results if r["result"] in SENT)
	try:
		frappe.get_doc(
			{
				"doctype": "Notification Log",
				"for_user": user,
				"type": "Alert",
				"document_type": "RD Item",
				"document_name": item,
				"subject": _("Sending to Wikisource: {0}. {1} of {2} pages sent.").format(
					_(state["state"]), sent, len(asked)
				),
			}
		).insert(ignore_permissions=True)
	except Exception:
		frappe.log_error(title="Research Desk: Wikisource send notification not sent")
	frappe.db.commit()


@frappe.whitelist()
@features.needs("repositories")
def send_state(item: str) -> dict:
	"""How the background send of this book is going: {state, done, total, counts, current} (state is
	empty when none has been started). Only the person who started it."""
	_my_book(item)
	state = frappe.cache.get_value(_state_key(item)) or {}
	return state if state.get("user") == frappe.session.user else {}


@frappe.whitelist(methods=["POST"])
@features.needs("repositories")
def cancel_send(item: str) -> dict:
	"""Stop the background send after the page it is on. Pages already sent stay sent."""
	_my_book(item)
	state = frappe.cache.get_value(_state_key(item)) or {}
	if state.get("user") != frappe.session.user or state.get("state") not in ("queued", "running"):
		frappe.throw(_("No send of yours is running for this book."))
	frappe.cache.set_value(_state_key(item) + ":cancel", 1, expires_in_sec=86400)
	return {"cancelling": True}
