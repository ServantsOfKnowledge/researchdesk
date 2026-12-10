"""Item → Start on Wikisource: a book's PDF given to Wikimedia Commons, and its Index page made on a
Wikisource, so volunteers can proofread it there.

Under the sender's own Wikimedia account, after a review that shows the Commons file name and
description page, the Index page, and anything that stops it (a name taken, the same file already on
Commons, no Index template on that Wikisource). The sender confirms the scan is theirs to give under
its licence. One book at a time; the upload is refused, never forced, on any warning from Commons.
Afterwards the book is marked as started there, and *Send to Wikisource* can add its text to the pages.
"""

from __future__ import annotations

import os

import frappe
from frappe import _
from frappe.utils import cint, now_datetime

from sok_resdesk import features
from sok_resdesk.core import commons as cm
from sok_resdesk.core import wikimedia as wm
from sok_resdesk.core import wikisource as ws

SUMMARY = "Uploaded with SOK Research Desk, to be proofread on Wikisource"
MAX_BYTES = 1 << 30  # 1 GB: well within Commons' chunked upload limit, and what a book PDF needs
INDEX_TEMPLATE = "MediaWiki:Proofreadpage_index_template"


def _item(name: str):
	from sok_resdesk import wikimedia

	frappe.only_for(wikimedia.WORKERS)
	if not frappe.db.exists("RD Item", name):
		frappe.throw(_("No such item."))
	return frappe.get_doc("RD Item", name)


def _site(site: str) -> str:
	try:
		return ws.WikiClient(site or "").site
	except ws.WikiError as e:
		frappe.throw(_(str(e)))


def _pdf(doc) -> str:
	from sok_resdesk import pdfs

	return pdfs.pdf_path(doc.item_id) or ""


def _problem(doc, path: str, account: str) -> str:
	if not account:
		return _("Connect your own Wikimedia account first (Research Desk → Sharing → My Wikimedia Account).")
	if doc.wiki_index:
		return _("This book is already on Wikisource: {0}.").format(doc.wiki_index)
	if doc.commons_file:
		return _("Already sent to Commons as {0}.").format(doc.commons_file)
	if doc.visibility == "Cleared only":
		return _("This book is classified, so it is not published elsewhere.")
	if doc.access_status != "Open":
		return _("This book is not open to read here, so it is not published elsewhere.")
	if not (doc.licence_url or "").strip():
		return _("The book has no licence: set a Licence URL (Rights section) first.")
	if not cm.licence_for(doc.licence_url):
		return _(
			"Commons takes only free licences (CC0, CC BY, CC BY-SA, public domain). The licence this book carries is not one of them."
		)
	if not (doc.creator_display or "").strip():
		return _("Name the author (Creators) first: Commons credits the author.")
	if not path or not os.path.isfile(path):
		return _("The book's PDF is not held here, so there is no scan to give.")
	if os.path.getsize(path) > MAX_BYTES:
		return _("The PDF is over 1 GB: split it first.")
	return ""


def _exists(client, titles: list[str]) -> list[str]:
	"""Which of these pages already exist on the wiki."""
	if not titles:
		return []
	pages = client.get(action="query", prop="info", titles="|".join(titles)).get("query", {}).get("pages", [])
	return [p["title"] for p in pages if not p.get("missing")]


@frappe.whitelist()
@features.needs("repositories")
def plan(
	item: str,
	site: str = "kn.wikisource.org",
	filename: str = "",
	description: str = "",
	categories: str = "",
) -> dict:
	"""What would be sent for this book, and anything that stops it. Writes nothing to Wikimedia."""
	from sok_resdesk import wikimedia
	from sok_resdesk.catalogue import base_url

	doc = _item(item)
	site = _site(site)
	path = _pdf(doc)
	account = frappe.db.get_value(wikimedia.DOCTYPE, frappe.session.user, "wikimedia_user") or ""
	name = cm.clean_name(filename) or cm.file_name(doc.title, "pdf", str(doc.year or ""))
	if not name.lower().endswith(".pdf"):
		name += ".pdf"
	lang = site.split(".")[0] if site.endswith(".wikisource.org") else (doc.language or "")[:3]
	cats = cm.split_names(categories)
	licence = cm.licence_for(doc.licence_url)
	desc = (description or "").strip() or ". ".join(x for x in (doc.title, doc.description) if x)
	out = {
		"account": account,
		"problem": _problem(doc, path, account),
		"site": site,
		"filename": name,
		"description": desc,
		"categories": cats,
		"licence": licence[1] if licence else "",
		"author": doc.creator_display or "",
		"size": os.path.getsize(path) if path and os.path.isfile(path) else 0,
		"index_title": f"Index:{name}",
		"index_wikitext": ws.index_page(
			title=doc.title or name,
			author=doc.creator_display or "",
			language=lang,
			publisher=doc.publisher or "",
			place=doc.place or "",
			year=str(doc.year or ""),
			remarks=_("Scanned and digitised by {0}; sent from SOK Research Desk.").format(
				frappe.db.get_single_value("RD Settings", "portal_title") or "the library"
			),
		),
		"duplicate": [],
		"name_taken": False,
		"index_taken": False,
		"no_index_template": False,
		"missing_categories": [],
	}
	if licence:
		out["wikitext"] = cm.description_page(
			description=desc,
			lang=lang,
			taken=str(doc.year or ""),
			author=doc.creator_display or "",
			source=f"{base_url()}/library/item/{doc.item_id}",
			licence=licence[0],
			categories=cats,
			accession=doc.item_id,
		)
	if out["problem"]:
		return out
	from sok_resdesk.core.wikimedia import WikimediaClient

	try:
		commons = WikimediaClient.for_site(cm.SITE, wikimedia.need_account())
		if "upload" not in set(commons.whoami()["rights"]):
			out["problem"] = _(
				"Your token is not allowed to upload files: register the consumer again with “Upload new files” granted."
			)
			return out
		found = commons.get(action="query", list="allimages", aisha1=cm.sha1_of(path), ailimit=5)
		out["duplicate"] = [i["name"] for i in found.get("query", {}).get("allimages", [])]
		out["name_taken"] = bool(_exists(commons, [f"File:{name}"]))
		wanted = [f"Category:{c}" for c in cats]
		have = _exists(commons, wanted)
		out["missing_categories"] = [t.split(":", 1)[1] for t in wanted if t not in have]
		wiki = WikimediaClient.for_site(site, wikimedia.need_account())
		out["index_taken"] = bool(_exists(wiki, [out["index_title"]]))
		out["no_index_template"] = not _exists(wiki, [INDEX_TEMPLATE])
	except wm.WikimediaError as e:
		frappe.throw(_("Wikimedia did not answer as expected: {0}").format(str(e)[:300]))
	if out["no_index_template"]:
		out["problem"] = _("{0} has no Index template, so it cannot take Index pages made here.").format(site)
	return out


@frappe.whitelist(methods=["POST"])
@features.needs("repositories")
def send(
	item: str,
	site: str = "kn.wikisource.org",
	filename: str = "",
	description: str = "",
	categories: str = "",
	confirmed: int = 0,
) -> dict:
	"""Upload the reviewed PDF to Commons and make its Index page. The plan is made again first."""
	from sok_resdesk import wikimedia

	if not cint(confirmed):
		frappe.throw(_("Confirm that the scan is yours to give under this licence."))
	p = plan(item, site, filename, description, categories)
	if p["problem"]:
		frappe.throw(p["problem"])
	if p["duplicate"]:
		frappe.throw(_("Commons already has this file as {0}.").format(", ".join(p["duplicate"])))
	if p["name_taken"]:
		frappe.throw(
			_("A file called {0} already exists on Commons: choose another name.").format(p["filename"])
		)
	if p["index_taken"]:
		frappe.throw(
			_("{0} already exists on {1}: choose another file name.").format(p["index_title"], p["site"])
		)
	if p["missing_categories"]:
		frappe.throw(
			_("These categories do not exist on Commons: {0}. Choose existing ones.").format(
				", ".join(p["missing_categories"])
			)
		)
	doc = _item(item)
	token = wikimedia.need_account()
	commons = wm.WikimediaClient.for_site(cm.SITE, token)
	path = _pdf(doc)
	try:
		commons.upload_chunked(p["filename"], path, p["wikitext"], SUMMARY)
	except wm.WikimediaError as e:
		frappe.throw(_("Commons did not accept the file: {0}").format(str(e)[:300]))
	result = {
		"file": p["filename"],
		"file_url": f"https://{cm.SITE}/wiki/File:{p['filename'].replace(' ', '_')}",
		"index": p["index_title"],
		"index_url": ws.index_url(p["site"], p["index_title"]),
		"index_made": False,
		"problem": "",
	}
	me = frappe.db.get_value(wikimedia.DOCTYPE, frappe.session.user, "wikimedia_user")
	# the file is on Commons now: say so, whatever happens to the Index page
	frappe.db.set_value(
		"RD Item",
		doc.name,
		{"commons_file": p["filename"], "commons_sent_by": me, "commons_sent_on": now_datetime()},
		update_modified=False,
	)
	try:
		wiki = wm.WikimediaClient.for_site(p["site"], token)
		wiki.post(
			action="edit",
			title=p["index_title"],
			text=p["index_wikitext"],
			createonly=1,
			summary="New book, from SOK Research Desk",
			token=wiki.csrf(),
		)
		result["index_made"] = True
		frappe.db.set_value(
			"RD Item",
			doc.name,
			{"wiki_site": p["site"], "wiki_index": p["index_title"]},
			update_modified=False,
		)
	except wm.WikimediaError as e:
		result["problem"] = _(
			"The scan is on Commons, but its Index page was not made: {0}. Make it on {1} from the file's page."
		).format(str(e)[:200], p["site"])
	wikimedia.touch(frappe.session.user)
	doc.add_comment(
		"Info",
		_("{0} sent this book to Commons as {1} and {2} ({3}).").format(
			frappe.session.user,
			p["filename"],
			_("started it on {0}").format(p["site"])
			if result["index_made"]
			else _("did not make its Index page"),
			me,
		),
	)
	return result
