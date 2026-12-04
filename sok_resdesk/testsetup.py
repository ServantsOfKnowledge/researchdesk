"""Set-up for the Frappe test run (hooks.before_tests).

MariaDB 11.6 and later refuse a write to a row that another transaction changed after this one's snapshot
(error 1020, "Record has changed since last read"). Code that runs in production retries that (dbretry.py),
but a test reads a record and then updates it on one connection while the scheduler and workers write
settings and users on others, so a test failed now and then, in a different place each time. For the test
run's own connection the old behaviour is restored; no server or production setting changes.
"""

import frappe


def before_tests() -> None:
	try:
		frappe.db.sql("set session innodb_snapshot_isolation = OFF")
	except Exception:
		pass  # a server without the setting (MariaDB before 11.6, MySQL) never refused the write
