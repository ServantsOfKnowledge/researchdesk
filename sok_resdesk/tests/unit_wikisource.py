"""Wikisource wikitext, names and the API client (no Frappe, no network)."""

import pytest

from sok_resdesk.core import wikisource as ws
from sok_resdesk.tests import wikisource_fixtures as fx
from sok_resdesk.tests.wikisource_fixtures import Session


def test_a_page_text_is_plain_and_has_its_quality():
	page = ws.parse_page(fx.PAGE_VALIDATED)
	assert page["quality"] == 4 and page["user"] == "Volunteer"
	# header and footer (noinclude) gone, {{larger}} unwrapped, other templates and notes dropped,
	# links give their label, bold marks removed
	assert page["text"] == "ಮೊದಲ ಪುಟ\n\nಕನಕದಾಸ ಹೇಳಿದ ಹರಿಯ ಮಹಿಮೆ."
	assert ws.parse_page(fx.PAGE_PROOFREAD) == {"quality": 3, "user": "Reader", "text": "ಎರಡನೇ ಪುಟ"}
	assert ws.parse_page(fx.PAGE_BLANK)["text"] == "" and ws.parse_page("no tag at all")["quality"] == 0


def test_plain_handles_markup_without_losing_words():
	assert ws.plain("A '''bold''' and ''italic'' word<br/>next [http://x.org a site] <!-- c -->") == (
		"A bold and italic word\nnext a site"
	)
	assert ws.plain("{{sc|Small caps}} {{unknown|gone}} [[File:x.jpg|thumb]]{{c|{{larger|nested}}}}") == (
		"Small caps  nested"
	)
	assert ws.plain("") == ""


def test_the_index_fields():
	f = ws.parse_index(fx.INDEX)
	assert f["title"] == "ಕನಕದಾಸ ಕೀರ್ತನೆಗಳು"  # the link inside kept as its label
	assert f["author"] == "Kanakadasa; Other Poet" and f["year"] == "1931" and f["language"] == "kn"
	assert f["publisher"] == "Mysore Press" and f["source"] == "pdf"
	assert "volume" not in f and "isbn" not in f  # empty fields are left out


def test_catalogue_metadata_from_an_index():
	m = ws.meta(
		ws.parse_index(fx.INDEX), site="kn.wikisource.org", index_title="Index:Kanaka.pdf", pages=5, scan="x"
	)
	assert m["title"] == ["ಕನಕದಾಸ ಕೀರ್ತನೆಗಳು"] and m["creator"] == ["Kanakadasa", "Other Poet"]
	assert m["language"] == ["kn"] and m["date"] == "1931" and m["licenseurl"] == ws.LICENCE
	assert "CC BY-SA" in m["rights"]
	bare = ws.meta({}, site="sa.wikisource.org", index_title="Index:Some book.djvu", pages=0, scan="")
	assert bare["title"] == ["Some book"] and bare["language"] == ["sa"] and "creator" not in bare


def test_names_and_addresses():
	assert ws.item_id_for("kn.wikisource.org", "Index:Kanaka.pdf") == "ws-kn-Kanaka.pdf"
	assert ws.item_id_for("kn.wikisource.org", "Index:ಕನಕ.pdf") == "ws-kn-ಕನಕ.pdf"
	assert ws.page_number("Page:Kanaka.pdf/12", "Kanaka.pdf") == 12
	assert ws.page_number("Page:Other.pdf/12", "Kanaka.pdf") is None
	assert ws.page_number("Page:Kanaka.pdf/note", "Kanaka.pdf") is None
	assert ws.image_url("kn.wikisource.org", "Some book.pdf", 0) == (
		"https://kn.wikisource.org/wiki/Special:Redirect/file/Some_book.pdf?page=1&width=1000"
	)
	assert ws.index_url("kn.wikisource.org", "Index:Some book.pdf").endswith("/wiki/Index:Some_book.pdf")


@pytest.mark.parametrize(
	"site", ["kn.wikisource.org", "wikisource.org", "https://sa.wikisource.org/", "SA.WikiSource.org"]
)
def test_client_accepts_wikisource_addresses(site):
	assert ws.WikiClient(site).api.endswith("/w/api.php")


@pytest.mark.parametrize(
	"site", ["example.org", "kn.wikipedia.org", "localhost", "evil.org/wikisource.org", ""]
)
def test_client_refuses_any_other_site(site):
	with pytest.raises(ws.WikiError):
		ws.WikiClient(site)


def client(*answers):
	return ws.WikiClient("kn.wikisource.org", delay=0, session=Session(*answers))


def test_the_client_reads_a_book():
	c = client(fx.SITEINFO)
	assert c.namespaces() == (252, 250)
	assert list(client(fx.CATEGORY).indexes_in_category("Books")) == [
		"Index:Kanaka.pdf",
		"Index:Other book.djvu",
	]
	assert "Kanakadasa" in client(fx.INDEX_API).wikitext("Index:Kanaka.pdf")
	assert client(fx.FILEINFO).file_pages("Kanaka.pdf") == 5
	pages = list(client(fx.PAGES).pages("Kanaka.pdf"))
	assert [(p["leaf"], p["quality"]) for p in pages] == [(0, 4), (1, 3), (2, 1), (3, 0)]  # /note is no page


def test_the_client_follows_continuation_and_reports_errors():
	first = {**fx.PAGES, "continue": {"gapcontinue": "Kanaka.pdf/5", "continue": "gapcontinue||"}}
	more = fx.api_pages({"Page:Kanaka.pdf/5": fx.PAGE_PROOFREAD})
	c = client(first, more)
	assert [p["leaf"] for p in c.pages("Kanaka.pdf")] == [0, 1, 2, 3, 4]
	assert c.session.asked[1]["gapcontinue"] == "Kanaka.pdf/5"
	with pytest.raises(ws.WikiError, match="is not on"):
		client({"query": {"pages": [{"title": "Index:X", "missing": True}]}}).wikitext("Index:X")
	with pytest.raises(ws.WikiError, match="Bad title"):
		client({"error": {"code": "badtitle", "info": "Bad title"}}).wikitext("x")


def test_a_books_levels_become_counts_and_a_percentage():
	levels = ws.levels_string({0: 4, 1: 3, 2: 1, 4: 2, 5: 0}, 7)
	assert levels == "431-20-"
	assert ws.progress(levels) == {
		"total": 7,
		"validated": 1,
		"proofread": 1,
		"problematic": 1,
		"not_proofread": 1,
		"no_text": 3,
		"percent": 29,
	}
	assert ws.progress("")["percent"] == 0 and ws.levels_string({}, 0) == ""


def test_a_new_index_page_reads_back_as_the_books_details():
	page = ws.index_page(
		title="ಕನಕದಾಸ", author="A", language="kn", publisher="P", place="Mysore", year="1931", remarks="r\nr2"
	)
	assert page.startswith("{{:MediaWiki:Proofreadpage_index_template\n|Type=book")
	assert "|Pages=<pagelist />" in page and "|Remarks=r r2" in page
	fields = ws.parse_index(page)
	assert (fields["title"], fields["language"], fields["address"], fields["year"]) == (
		"ಕನಕದಾಸ",
		"kn",
		"Mysore",
		"1931",
	)


def test_every_index_page_of_a_wikisource_is_listed_across_batches():
	first = {
		"query": {"allpages": [{"title": "Index:A.pdf"}, {"title": "Index:B.pdf"}]},
		"continue": {"apcontinue": "C", "continue": "-||"},
	}
	last = {"query": {"allpages": [{"title": "Index:C.djvu"}]}}
	assert list(client(first, last).all_indexes()) == ["Index:A.pdf", "Index:B.pdf", "Index:C.djvu"]


def test_recent_changes_become_changes_by_book_in_the_wikis_own_namespaces():
	first = {
		"query": {
			"recentchanges": [
				{"title": "ಪುಟ:Kanaka.pdf/3", "ns": 250, "user": "A", "timestamp": "t1"},
				{"title": "ಸೂಚಿ:Kanaka.pdf", "ns": 252, "user": "B", "timestamp": "t2"},
			]
		},
		"continue": {"rccontinue": "x", "continue": "-||"},
	}
	last = {
		"query": {
			"recentchanges": [
				{"title": "ಪುಟ:Odd.pdf/note", "ns": 250, "user": "C"},
				{"title": "ಮುಖ್ಯ", "ns": 0, "user": "D"},
				{"title": "ಪುಟ:Other.djvu/12", "ns": 250, "user": "E", "timestamp": "t3"},
			]
		}
	}
	changes = ws.changes_by_book(client(first, last).recent_changes("2026-12-01T00:00:00Z"))
	assert changes == {
		"Kanaka.pdf": [
			{"leaf": 2, "user": "A", "timestamp": "t1"},
			{"leaf": None, "user": "B", "timestamp": "t2"},
		],
		"Other.djvu": [{"leaf": 11, "user": "E", "timestamp": "t3"}],
	}


def test_author_links_in_an_index_page_are_found_by_name():
	assert ws.author_links(fx.INDEX) == {"Kanakadasa": "Kanakadasa", "Other Poet": "Other"}
	assert ws.author_links("|Author=A plain name\n|Year=1900") == {}
	assert ws.author_links("|Author=[[Author:Basava]]\n|Year=1900") == {"Basava": "Basava"}


def test_a_pages_wikidata_item_is_read_from_its_page_props():
	linked = {"query": {"pages": [{"title": "Author:X", "pageprops": {"wikibase_item": "Q42"}}]}}
	missing = {"query": {"pages": [{"title": "Author:Y", "missing": True}]}}
	bare = {"query": {"pages": [{"title": "Author:Z"}]}}
	assert client(linked).wikidata_item("Author:X") == "Q42"
	assert client(missing).wikidata_item("Author:Y") == ""
	assert client(bare).wikidata_item("Author:Z") == ""


def test_printed_page_numbers_come_from_the_pagelist():
	assert ws.pagelist_labels("|Pages=<pagelist 1to3=roman 4=1 />", 7) == [
		"i",
		"ii",
		"iii",
		"1",
		"2",
		"3",
		"4",
	]
	assert ws.pagelist_labels("<pagelist 1=Cover 2to3=– 4=1 8=highroman />", 10) == [
		"Cover",
		"",
		"",
		"1",
		"2",
		"3",
		"4",
		"I",
		"II",
		"III",
	]
	assert (
		ws.pagelist_labels("no list here", 3) == ["1", "2", "3"] == ws.pagelist_labels("<pagelist />", 3)[:3]
	)


def test_a_category_can_be_read_with_its_subcategories():
	top = {
		"query": {
			"categorymembers": [
				{"ns": 252, "title": "Index:A.pdf"},
				{"ns": 14, "title": "Category:Poems"},
			]
		}
	}
	sub = {
		"query": {
			"categorymembers": [{"ns": 252, "title": "Index:B.pdf"}, {"ns": 14, "title": "Category:Top"}]
		}
	}
	# the subcategory points back at its parent: each category is read once
	both = list(client(top, sub).indexes_in_category("Category:Top", subcategories=2))
	assert both == ["Index:A.pdf", "Index:B.pdf"]
	only = {"query": {"categorymembers": [{"ns": 252, "title": "Index:A.pdf"}]}}
	assert list(client(only).indexes_in_category("Top")) == ["Index:A.pdf"]
