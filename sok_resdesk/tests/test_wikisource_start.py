"""0.149: starting a book on Wikisource: what stops a book from being sent (no Wikimedia is contacted)."""

import os
import tempfile

import frappe
from frappe.tests import IntegrationTestCase

from sok_resdesk import wikisource_start as start

LICENCE = "https://creativecommons.org/licenses/by-sa/4.0/"


def book(**over):
	doc = {
		"wiki_index": "",
		"commons_file": "",
		"visibility": "Public",
		"access_status": "Open",
		"licence_url": LICENCE,
		"creator_display": "A. Author",
	}
	doc.update(over)
	return frappe._dict(doc)


class TestStartOnWikisource(IntegrationTestCase):
	def setUp(self):
		fd, self.pdf = tempfile.mkstemp(suffix=".pdf")
		os.write(fd, b"%PDF-1.4")
		os.close(fd)
		self.addCleanup(os.remove, self.pdf)

	def problem(self, doc=None, path=None, account="Volunteer"):
		return start._problem(doc or book(), self.pdf if path is None else path, account)

	def test_a_book_that_can_go_has_no_problem(self):
		self.assertEqual(self.problem(), "")

	def test_each_thing_that_stops_a_book_is_said(self):
		self.assertIn("Connect your own", self.problem(account=""))
		self.assertIn("already on Wikisource", self.problem(book(wiki_index="Index:X.pdf")))
		self.assertIn("Already sent to Commons", self.problem(book(commons_file="X.pdf")))
		self.assertIn("classified", self.problem(book(visibility="Cleared only")))
		self.assertIn("not open", self.problem(book(access_status="Restricted")))
		self.assertIn("no licence", self.problem(book(licence_url="")))
		self.assertIn("free licences", self.problem(book(licence_url="https://example.org/all-rights")))
		self.assertIn("Name the author", self.problem(book(creator_display="")))
		self.assertIn("not held here", self.problem(path="/nonexistent/book.pdf"))
		self.assertIn("not held here", self.problem(path=""))

	def test_only_wikisource_addresses_are_taken(self):
		self.assertEqual(start._site("https://KN.wikisource.org/"), "kn.wikisource.org")
		with self.assertRaises(frappe.ValidationError):
			start._site("evil.example.com")
