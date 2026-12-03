from unittest import mock

import frappe
from frappe.tests.utils import FrappeTestCase
from werkzeug.exceptions import ServiceUnavailable

from go1_cms import agent


class TestPausedWebsite(FrappeTestCase):
	def test_pages_and_builder_are_refused_and_sign_in_is_not(self):
		with mock.patch.object(agent, "_paused", return_value={"Shop"}), \
			mock.patch.object(agent, "_domains", return_value={"shop.example.com": "Shop"}):
			for path in ("/", "/about", "/cms", "/cms/home"):
				with self.assertRaises(ServiceUnavailable):
					agent._refuse_paused(frappe._dict(path=path), "shop.example.com:443")
			for path in ("/api/method/ping", "/login", "/assets/x.js"):
				agent._refuse_paused(frappe._dict(path=path), "shop.example.com")
