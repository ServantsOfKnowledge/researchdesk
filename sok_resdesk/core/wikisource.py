"""Books from Wikisource (any language's: kn.wikisource.org, sa.wikisource.org, wikisource.org…).

Wikisource keeps a transcription of a scanned book as an **Index** page (the book: title, author,
year, publisher…) and a **Page** for every scanned page (its text, with a proofreading level).
This module reads those through the MediaWiki API; nothing here imports Frappe:

* :class:`WikiClient`: the API, politely (one request at a time, a pause between, a descriptive
  User-Agent), with the API's continuation followed;
* ``parse_index`` / ``parse_page`` / ``plain``: the wikitext of an Index and of a Page turned
  into the book's details and each page's plain text and quality;
* ``item_id_for``, ``image_url``, ``meta``: how a book is named, where its page images are, and
  the archive.org-style metadata the catalogue's clean-up reads.

The text is Wikisource contributors' work under CC BY-SA 4.0; the scan has its own rights
(Commons or the library it came from). The book is catalogued with both said.
"""

from __future__ import annotations

import difflib
import re
import time
from urllib.parse import quote

import requests

USER_AGENT = "SOK-ResearchDesk (+https://github.com/ServantsOfKnowledge/researchdesk; wikisource reader)"
INDEX_NS, PAGE_NS = 252, 250  # Proofread Page's namespaces (canonical names Index and Page)
LICENCE = "https://creativecommons.org/licenses/by-sa/4.0/"
RIGHTS = "Text: Wikisource contributors, CC BY-SA 4.0. The scan has its own rights; see its file page."
# a page's proofreading level (the <pagequality level="…"/> of its wikitext)
QUALITY = {0: "without text", 1: "not proofread", 2: "problematic", 3: "proofread", 4: "validated"}
MIN_LEVEL = {"Any text": 1, "Proofread": 3, "Validated": 4}
PAGE_WIDTH = 1000


class WikiError(Exception):
	pass


# -- the API -----------------------------------------------------------------------------------------


class WikiClient:
	def __init__(self, site: str, delay: float = 0.3, session=None, timeout: int = 60):
		self.site = site.strip().lower().removeprefix("https://").removeprefix("http://").strip("/")
		if not re.fullmatch(r"[a-z0-9.-]+\.(wikisource\.org|wikimedia\.org)|wikisource\.org", self.site):
			raise WikiError("Give a Wikisource address such as kn.wikisource.org")
		self.delay = delay
		self.timeout = timeout
		self.session = session or requests.Session()
		self.session.headers["User-Agent"] = USER_AGENT
		self._last = 0.0

	@property
	def api(self) -> str:
		return f"https://{self.site}/w/api.php"

	def get(self, **params) -> dict:
		wait = self.delay - (time.monotonic() - self._last)
		if wait > 0:
			time.sleep(wait)
		params = {"format": "json", "formatversion": 2, **params}
		for attempt in range(4):
			try:
				resp = self.session.get(self.api, params=params, timeout=self.timeout)
				self._last = time.monotonic()
				if resp.status_code in (429, 502, 503, 504):
					time.sleep(2**attempt * 2)
					continue
				if resp.status_code != 200:
					raise WikiError(f"{self.site}: HTTP {resp.status_code}")
				data = resp.json()
				if "error" in data:
					raise WikiError(f"{self.site}: {data['error'].get('info') or data['error'].get('code')}")
				return data
			except (requests.RequestException, ValueError) as e:
				if attempt == 3:
					raise WikiError(f"{self.site}: {e}") from e
				time.sleep(2**attempt)
		raise WikiError(f"{self.site}: gave up after retries")

	def query(self, **params):
		"""Every page of an API query's results (its `continue` followed): yields each response."""
		cont: dict = {}
		while True:
			data = self.get(action="query", **params, **cont)
			yield data
			cont = data.get("continue") or {}
			if not cont:
				return

	# what the site calls its namespaces: Proofread Page's are 252 (Index) and 250 (Page), but a
	# site may differ; its canonical names say
	def namespaces(self) -> tuple[int, int]:
		data = self.get(action="query", meta="siteinfo", siprop="namespaces")
		found = {}
		for ns in (data.get("query", {}).get("namespaces") or {}).values():
			canonical = ns.get("canonical")
			if canonical in ("Index", "Page"):
				found[canonical] = int(ns["id"])
		return found.get("Index", INDEX_NS), found.get("Page", PAGE_NS)

	def indexes_in_category(self, category: str, index_ns: int = INDEX_NS, subcategories: int = 0):
		"""Titles of the Index pages in a category. With `subcategories`, also those in its subcategories,
		that many levels down (each category read once)."""
		seen: set = set()

		def walk(cat: str, depth: int):
			if cat in seen:
				return
			seen.add(cat)
			kinds = "page|subcat" if depth else "page"
			spaces = f"{index_ns}|14" if depth else index_ns
			subs = []
			for data in self.query(
				list="categorymembers", cmtitle=cat, cmnamespace=spaces, cmlimit=500, cmtype=kinds
			):
				for m in data.get("query", {}).get("categorymembers", []):
					if m.get("ns") == 14:
						subs.append(m["title"])
					else:
						yield m["title"]
			for sub in subs:
				yield from walk(sub, depth - 1)

		yield from walk(category if ":" in category else f"Category:{category}", max(int(subcategories), 0))

	def all_indexes(self, index_ns: int = INDEX_NS):
		"""Titles of every Index page on the wiki (redirects left out), in name order."""
		for data in self.query(
			list="allpages", apnamespace=index_ns, aplimit=500, apfilterredir="nonredirects"
		):
			for m in data.get("query", {}).get("allpages", []):
				yield m["title"]

	def recent_changes(self, since: str, index_ns: int = INDEX_NS, page_ns: int = PAGE_NS):
		"""Yields {"title", "user", "timestamp"} of every edit or new Index or Page since `since` (an ISO
		time), oldest first. The wiki keeps recent changes for about a month only."""
		for data in self.query(
			list="recentchanges",
			rcstart=since,
			rcdir="newer",
			rcnamespace=f"{index_ns}|{page_ns}",
			rctype="edit|new",
			rcprop="title|user|timestamp",
			rclimit=500,
		):
			for c in data.get("query", {}).get("recentchanges", []):
				yield {
					"title": c["title"],
					"ns": c.get("ns"),
					"user": c.get("user", ""),
					"timestamp": c.get("timestamp", ""),
				}

	def wikidata_item(self, title: str) -> str:
		"""The Wikidata item (Q123) a page is linked to, or '' (a page with none, or that is missing)."""
		data = self.get(action="query", prop="pageprops", ppprop="wikibase_item", titles=title, redirects=1)
		for p in data.get("query", {}).get("pages") or []:
			if not p.get("missing"):
				return (p.get("pageprops") or {}).get("wikibase_item", "")
		return ""

	def wikitext(self, title: str) -> str:
		data = self.get(
			action="query", prop="revisions", rvprop="content", rvslots="main", titles=title, redirects=1
		)
		pages = data.get("query", {}).get("pages") or []
		if not pages or pages[0].get("missing"):
			raise WikiError(f"{title} is not on {self.site}")
		return pages[0]["revisions"][0]["slots"]["main"]["content"]

	def file_pages(self, filename: str) -> int:
		"""How many pages the scan (File:X.pdf) has, or 0 when the wiki doesn't say."""
		data = self.get(
			action="query", prop="imageinfo", iiprop="size", titles=f"File:{filename}", redirects=1
		)
		pages = data.get("query", {}).get("pages") or []
		info = (pages[0].get("imageinfo") or [{}])[0] if pages else {}
		return int(info.get("pagecount") or 0)

	def pages(self, filename: str, page_ns: int = PAGE_NS):
		"""Yields {"leaf", "quality", "user", "text"} for every Page of the scan that exists
		(leaf counts from 0; page 1 of the scan is leaf 0), in scan order."""
		got = []
		for data in self.query(
			generator="allpages",
			gapnamespace=page_ns,
			gapprefix=f"{filename}/",
			gaplimit=50,
			prop="revisions",
			rvprop="content",
			rvslots="main",
		):
			for p in data.get("query", {}).get("pages", []):
				number = page_number(p.get("title", ""), filename)
				revs = p.get("revisions") or []
				if number is None or not revs:
					continue
				parsed = parse_page(revs[0]["slots"]["main"]["content"])
				got.append({"leaf": number - 1, **parsed})
		yield from sorted(got, key=lambda p: p["leaf"])


def levels_string(seen: dict, total: int) -> str:
	"""One character per scan page: its level (0–4) on the wiki, or - when the page is not there."""
	return "".join(str(seen[i]) if i in seen else "-" for i in range(max(int(total), 0)))


def progress(levels: str) -> dict:
	"""How far the book is on the wiki, from `levels_string`: counts by level, and the percent proofread
	(proofread or validated). A page that is missing or has no text counts as *no text*."""
	levels = levels or ""
	count = {c: levels.count(c) for c in "01234-"}
	total = len(levels)
	return {
		"total": total,
		"validated": count["4"],
		"proofread": count["3"],
		"problematic": count["2"],
		"not_proofread": count["1"],
		"no_text": count["0"] + count["-"],
		"percent": round(100 * (count["3"] + count["4"]) / total) if total else 0,
	}


# -- names and addresses -----------------------------------------------------------------------------


def filename_of(index_title: str) -> str:
	"""`Index:Some book.pdf` → `Some book.pdf`."""
	return index_title.split(":", 1)[1].strip() if ":" in index_title else index_title.strip()


def page_number(page_title: str, filename: str) -> int | None:
	"""`Page:Some book.pdf/12` → 12."""
	m = re.search(r"/(\d+)$", page_title)
	return int(m.group(1)) if m and filename_of(page_title).startswith(f"{filename}/") else None


def changes_by_book(changes, index_ns: int = INDEX_NS, page_ns: int = PAGE_NS) -> dict:
	"""{scan file name: [{"leaf", "user", "timestamp"}, …]} from recent changes. A change to a book's
	Index page has leaf None; one to `Page:Name.pdf/12` has leaf 11. Other pages are ignored. The
	namespaces are told by number, since each wiki names Index and Page in its own language."""
	out: dict = {}
	for c in changes:
		title = c.get("title", "")
		if ":" not in title:
			continue
		rest = title.split(":", 1)[1].strip()
		if c.get("ns") == index_ns:
			name, leaf = rest, None
		elif c.get("ns") == page_ns and (m := re.fullmatch(r"(.+)/(\d+)", rest)):
			name, leaf = m.group(1), int(m.group(2)) - 1
		else:
			continue
		out.setdefault(name, []).append(
			{"leaf": leaf, "user": c.get("user", ""), "timestamp": c.get("timestamp", "")}
		)
	return out


def item_id_for(site: str, index_title: str) -> str:
	"""The book's identifier here: `ws-kn-Some-book.pdf` (language, then the scan's name)."""
	lang = site.split(".")[0] if site.endswith(".wikisource.org") else "ws"
	name = re.sub(r"[^\w.-]+", "-", filename_of(index_title), flags=re.UNICODE).strip("-")
	return f"ws-{lang}-{name}"[:140]


def index_url(site: str, index_title: str) -> str:
	return f"https://{site}/wiki/{quote(index_title.replace(' ', '_'), safe=':/_(),.-')}"


def file_url(site: str, filename: str) -> str:
	"""The scan itself (a PDF or DjVu), as Wikimedia serves it."""
	return f"https://{site}/wiki/Special:Redirect/file/{quote(filename.replace(' ', '_'), safe='_(),.-')}"


def image_url(site: str, filename: str, leaf: int, width: int = PAGE_WIDTH) -> str:
	"""One page of the scan as an image (the wiki draws it from the PDF or DjVu)."""
	return f"{file_url(site, filename)}?page={int(leaf) + 1}&width={int(width)}"


# -- wikitext → text ----------------------------------------------------------------------------------

_NOINCLUDE = re.compile(r"<noinclude>.*?</noinclude>", re.S | re.I)
_COMMENT = re.compile(r"<!--.*?-->", re.S)
_REF = re.compile(r"<ref\b[^>]*?/>|<ref\b[^>]*>.*?</ref>", re.S | re.I)
_QUALITY = re.compile(r"<pagequality\b([^>]*)/?>", re.I)
_ATTR = re.compile(r'(\w+)\s*=\s*"([^"]*)"')
# templates that only format their text: the text is kept; any other template is dropped
FORMATTING = {
	"larger", "smaller", "x-larger", "xx-larger", "xxx-larger", "fine", "sc", "asc", "c", "center",
	"centre", "right", "r", "left", "nowrap", "hi", "hanging indent", "float right", "float left",
	"dropinitial", "di", "drop initial", "ditto", "bold", "italic", "u", "uc", "lc", "rule", "block center",
}  # fmt: skip
_TEMPLATE = re.compile(r"\{\{([^{}|]*)((?:\|[^{}]*)?)\}\}")


def _template(m: re.Match) -> str:
	name = re.sub(r"\s+", " ", m.group(1)).strip().lower()
	if name not in FORMATTING:
		return ""
	args = [a for a in m.group(2).split("|")[1:] if "=" not in a.split("[[")[0] or a.startswith("1=")]
	text = args[0] if name in ("hi", "hanging indent") and len(args) > 1 else (args[-1] if args else "")
	return text[2:] if text.startswith("1=") else text


def plain(wikitext: str) -> str:
	"""A page's wikitext as plain text: templates that only format are unwrapped, any other
	dropped; links give their label; bold, italic, tags and notes go. Approximate by design:
	good for finding words and reading, not for typesetting."""
	text = _NOINCLUDE.sub("", wikitext or "")
	text = _COMMENT.sub("", text)
	text = _REF.sub("", text)
	for _ in range(8):  # innermost templates first
		new = _TEMPLATE.sub(_template, text)
		if new == text:
			break
		text = new
	text = re.sub(
		r"\{\|.*?\|\}", lambda m: re.sub(r"^[|!+-].*?\|", "", m.group(0), flags=re.M), text, flags=re.S
	)
	text = re.sub(r"\[\[(?:File|Image|Category|[a-z]{2}):[^\]]*\]\]", "", text, flags=re.I)
	text = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", text)
	text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)
	text = re.sub(r"\[(?:https?:)?//\S+\s+([^\]]+)\]", r"\1", text)
	text = re.sub(r"'{2,5}", "", text)
	text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
	text = re.sub(
		r"</?(?:poem|div|span|small|big|sup|sub|center|section|pages|templatestyles)[^>]*>",
		"",
		text,
		flags=re.I,
	)
	text = re.sub(r"<[^>]+>", "", text)
	text = re.sub(r"[ \t]+\n", "\n", text)
	return re.sub(r"\n{3,}", "\n\n", text).strip()


def parse_page(wikitext: str) -> dict:
	"""{"quality": 0–4, "user": who proofread or validated it, "text": plain text}."""
	m = _QUALITY.search(wikitext or "")
	attrs = dict(_ATTR.findall(m.group(1))) if m else {}
	try:
		level = int(attrs.get("level", 0))
	except ValueError:
		level = 0
	body = re.sub(r"<noinclude>.*?</noinclude>", "", wikitext or "", flags=re.S | re.I)
	return {"quality": min(max(level, 0), 4), "user": attrs.get("user", ""), "text": plain(body)}


# -- sending a page back -----------------------------------------------------------------------------

_HEAD = re.compile(r"\A\s*<noinclude>.*?</noinclude>", re.S | re.I)
_FOOT = re.compile(r"<noinclude>(?:(?!<noinclude>).)*</noinclude>\s*\Z", re.S | re.I)


def split_page(wikitext: str) -> tuple[str, str, str] | None:
	"""A Page's wikitext as (header, body, footer): the header and footer are the <noinclude>
	parts (quality tag, running head, notes) that are kept as they are. None when the page has
	no quality tag in its header (an unusual layout this module does not edit)."""
	m = _HEAD.match(wikitext or "")
	if not m or not _QUALITY.search(m.group(0)):
		return None
	rest = wikitext[m.end() :]
	f = _FOOT.search(rest)
	return m.group(0), rest[: f.start()] if f else rest, f.group(0) if f else ""


def same_text(a: str, b: str) -> bool:
	"""Whether two texts read the same (line ends, trailing spaces and blank-line runs ignored)."""
	norm = lambda t: re.sub(r"\n{2,}", "\n\n", "\n".join(x.rstrip() for x in (t or "").strip().splitlines()))  # noqa: E731
	return norm(a) == norm(b)


def markup_safe(body: str) -> bool:
	"""Whether `plain(body)` loses nothing: a body with templates, links, notes or formatting would
	lose them if replaced by plain text, so such pages are never overwritten from here."""
	return same_text(plain(body), body)


def new_page(text: str, level: int, user: str) -> str:
	"""The wikitext of a Page that does not exist yet: Proofread Page's usual header and footer."""
	head = (
		f'<noinclude><pagequality level="{int(level)}" user="{user}" /><div class="pagetext">\n\n</noinclude>'
	)
	return f"{head}{text.strip()}<noinclude>\n\n\n</div></noinclude>"


def merge_corrections(body: str, old_plain: str, new_text: str) -> str | None:
	"""A page's wikitext `body` with a person's corrections applied, keeping its templates, notes and
	formatting. `old_plain` is the plain text the person started from (`plain(body)`) and `new_text`
	what they made of it. Only corrections that change a line for another line are applied, each to a
	line of the plain text that is found exactly once in the wikitext; anything else (lines added,
	removed or split, a line that sits across markup or twice on the page) returns None, and the
	result must read exactly as `new_text` or None comes back: nothing is guessed."""
	old = [x.rstrip() for x in (old_plain or "").strip().splitlines()]
	new = [x.rstrip() for x in (new_text or "").strip().splitlines()]
	out = body
	for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
		if tag == "equal":
			continue
		if tag != "replace" or i2 - i1 != j2 - j1:
			return None
		for was, now in zip(old[i1:i2], new[j1:j2], strict=True):
			if len(was.strip()) < 3 or out.count(was) != 1:
				return None
			out = out.replace(was, now)
	return out if same_text(plain(out), new_text) else None


def build_page(head: str, text: str, foot: str, level: int, user: str) -> str:
	"""The page with its quality set to `level` by `user` and `text` as its body."""
	tag = f'<pagequality level="{int(level)}" user="{user}" />'
	head = _QUALITY.sub(lambda _m: tag, head, count=1)
	return f"{head}{text.strip()}{foot}"


def diff_lines(old: str, new: str, limit: int = 80) -> list[str]:
	lines = list(
		difflib.unified_diff(
			(old or "").splitlines(),
			(new or "").splitlines(),
			"Wikisource",
			"Research Desk",
			lineterm="",
			n=1,
		)
	)
	return lines[:limit] + (["…"] if len(lines) > limit else [])


def revisions(client, titles: list[str]) -> dict:
	"""{title: {"revid", "timestamp", "content"}} of the pages that exist (a missing page is absent).
	`client` is anything with `get(**params)` answering as the MediaWiki API does."""
	out: dict = {}
	for i in range(0, len(titles), 50):
		data = client.get(
			action="query",
			prop="revisions",
			rvprop="content|ids|timestamp",
			rvslots="main",
			titles="|".join(titles[i : i + 50]),
		)
		for p in data.get("query", {}).get("pages", []):
			revs = p.get("revisions") or []
			if p.get("missing") or not revs:
				continue
			r = revs[0]
			out[p["title"]] = {
				"revid": r.get("revid"),
				"timestamp": r.get("timestamp"),
				"content": r["slots"]["main"]["content"],
			}
	return out


# -- the Index page ----------------------------------------------------------------------------------

_ARG = re.compile(r"^\|\s*([A-Za-z_]+)\s*=(.*?)(?=^\|\s*[A-Za-z_]+\s*=|^\}\}|\Z)", re.S | re.M)


def index_page(
	*,
	title: str,
	author: str,
	language: str,
	publisher: str = "",
	place: str = "",
	year: str = "",
	remarks: str = "",
) -> str:
	"""The wikitext of a new Index page: Proofread Page's index template with the book's details, its
	pages listed by <pagelist /> (numbered afterwards by the volunteers)."""

	def clean(text: str) -> str:
		return re.sub(r"\s*\n\s*", " ", (text or "").strip()).replace("|", "{{!}}")

	rows = [
		("Type", "book"),
		("Title", clean(title)),
		("Language", clean(language)),
		("Author", clean(author)),
		("Publisher", clean(publisher)),
		("Address", clean(place)),
		("Year", clean(year)),
		("Source", "pdf"),
		("Image", "1"),
		("Progress", "C"),
		("Pages", "<pagelist />"),
		("Remarks", clean(remarks)),
		("Header", ""),
	]
	return "{{:MediaWiki:Proofreadpage_index_template\n" + "\n".join(f"|{k}={v}" for k, v in rows) + "\n}}"


_AUTHOR_LINK = re.compile(r"\[\[\s*Author:\s*([^|\]]+?)\s*(?:\|\s*([^\]]*?)\s*)?\]\]", re.I)
_AUTHOR_FIELD = re.compile(r"^\|\s*Author\s*=(.*?)(?=^\|\s*[A-Za-z_]+\s*=|^\}\}|\Z)", re.S | re.M | re.I)


def author_links(index_wikitext: str) -> dict:
	"""{name as shown: Author page} for the `[[Author:Page|Name]]` links in an Index page's Author field."""
	m = _AUTHOR_FIELD.search(index_wikitext or "")
	out = {}
	for page, label in _AUTHOR_LINK.findall(m.group(1) if m else ""):
		out[(label or page).strip()] = page.strip()
	return out


_PAGELIST = re.compile(r"<pagelist\b([^>]*?)/?>", re.I)
_PL_ATTR = re.compile(r'(\d+)(?:\s*to\s*(\d+))?\s*=\s*("[^"]*"|\S+)', re.I)
_ROMAN = [
	(1000, "m"),
	(900, "cm"),
	(500, "d"),
	(400, "cd"),
	(100, "c"),
	(90, "xc"),
	(50, "l"),
	(40, "xl"),
	(10, "x"),
	(9, "ix"),
	(5, "v"),
	(4, "iv"),
	(1, "i"),
]


def _roman(n: int, upper: bool = False) -> str:
	out = ""
	for value, sym in _ROMAN:
		while n >= value:
			out, n = out + sym, n - value
	return out.upper() if upper else out


def pagelist_labels(index_wikitext: str, total: int) -> list[str]:
	"""The printed page number of each scan page (index 0 is the first), from an Index page's
	`<pagelist 1to10=roman 11=1 />`. Supported: `roman`/`highroman` (i, ii… or I, II…) from a page on,
	a number (`11=1`: this page is 1 and counting goes on), and any other word for a page or a range
	(`1=Cover`, `2to3=–`). Pages before any instruction count 1, 2, 3… A page with no number gets ''.
	Without a page list, the scan page number."""
	m = _PAGELIST.search(index_wikitext or "")
	if not m:
		return [str(i + 1) for i in range(max(int(total), 0))]
	rules: dict = {}
	for first, last, value in _PL_ATTR.findall(m.group(1)):
		rules[int(first)] = (int(last) if last else None, value.strip('"'))
	labels, mode, counter, lit_until, lit = [], "arabic", 1, 0, ""
	for page in range(1, max(int(total), 0) + 1):
		if page in rules:
			last, value = rules[page]
			if value.lower() in ("roman", "highroman"):
				mode, counter, lit_until = value.lower(), 1, 0
			elif value.isdigit():
				mode, counter, lit_until = "arabic", int(value), 0
			else:  # a word, or a dash for no number, on this page or the range
				lit_until, lit = (last or page), ("" if value in ("-", "–", "—") else value)
		if page <= lit_until:
			labels.append(lit)
			continue
		labels.append(_roman(counter, mode == "highroman") if mode != "arabic" else str(counter))
		counter += 1
	return labels


def parse_index(wikitext: str) -> dict:
	"""The Index template's fields (Title, Author, Language, Publisher, Address, Year, Source,
	Remarks…) as plain strings, keys lower-cased; links and markup removed."""
	fields = {}
	for key, value in _ARG.findall(wikitext or ""):
		value = plain(value)
		if value:
			fields[key.strip().lower()] = value
	return fields


def meta(fields: dict, *, site: str, index_title: str, pages: int, scan: str) -> dict:
	"""The archive.org-style metadata the catalogue normalises, from an Index's fields."""
	filename = filename_of(index_title)
	title = fields.get("title") or re.sub(r"\.(pdf|djvu)$", "", filename, flags=re.I)
	authors = [a.strip() for a in re.split(r"\s*[;&]\s*|\s+and\s+", fields.get("author", "")) if a.strip()]
	out = {
		"title": [title],
		"creator": authors,
		"publisher": [fields["publisher"]] if fields.get("publisher") else [],
		"date": fields.get("year", ""),
		"language": [fields["language"]] if fields.get("language") else [site.split(".")[0]],
		"description": [fields["remarks"]] if fields.get("remarks") else [],
		"collection": [f"Wikisource ({site})"],
		"licenseurl": LICENCE,
		"rights": RIGHTS,
	}
	if scan:
		out["scan"] = scan
	return {k: v for k, v in out.items() if v}
