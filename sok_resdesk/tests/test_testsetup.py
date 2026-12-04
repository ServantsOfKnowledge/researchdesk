"""The test run asks the database for its old, forgiving snapshot rule."""

import frappe
from frappe.tests import IntegrationTestCase

from sok_resdesk import testsetup


class TestTestSetup(IntegrationTestCase):
	def test_snapshot_isolation_is_off_for_this_connection(self):
		has = frappe.db.sql("show variables like 'innodb_snapshot_isolation'")
		if not has:
			self.skipTest("this database has no innodb_snapshot_isolation")
		frappe.db.sql("set session innodb_snapshot_isolation = ON")
		testsetup.before_tests()
		self.assertEqual(frappe.db.sql("select @@session.innodb_snapshot_isolation")[0][0], 0)
