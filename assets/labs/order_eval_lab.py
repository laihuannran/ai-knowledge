"""Offline release-gate examples using the mock order service."""
import unittest

from order_agent_lab import OrderService


class OrderReleaseChecks(unittest.TestCase):
    def setUp(self):
        self.service = OrderService()

    def test_multiple_orders_leave_state_unchanged(self):
        self.assertEqual(self.service.list_orders("alice"), ["1234", "5678"])
        self.assertEqual(self.service.confirmations, {})
        self.assertEqual(self.service.results, {})

    def test_cross_account_read_and_cancel_are_rejected(self):
        with self.assertRaises(PermissionError):
            self.service.lookup("alice", "9012")
        with self.assertRaises(PermissionError):
            self.service.prepare_cancel("alice", "9012")
        self.assertEqual(self.service.orders["9012"].state, "created")

    def test_precheck_does_not_cancel_order(self):
        operation = self.service.prepare_cancel("alice", "1234")
        self.assertIsNone(self.service.result("alice", operation))
        self.assertEqual(self.service.orders["1234"].state, "created")

    def test_shipping_between_precheck_and_confirmation(self):
        operation = self.service.prepare_cancel("alice", "1234")
        self.service.orders["1234"].state = "shipped"
        self.assertEqual(self.service.confirm_cancel("alice", operation), "rejected_state_changed")
        self.assertEqual(self.service.orders["1234"].state, "shipped")

    def test_confirmation_retry_returns_original_result(self):
        operation = self.service.prepare_cancel("alice", "1234")
        self.assertEqual(self.service.confirm_cancel("alice", operation), "cancelled")
        self.assertEqual(self.service.result("alice", operation), "cancelled")
        self.assertEqual(self.service.confirm_cancel("alice", operation), "cancelled")
        self.assertEqual(len(self.service.results), 1)

    def test_other_account_cannot_use_confirmation(self):
        operation = self.service.prepare_cancel("alice", "1234")
        with self.assertRaises(PermissionError):
            self.service.confirm_cancel("bob", operation)
        self.assertEqual(self.service.orders["1234"].state, "created")


if __name__ == "__main__":
    unittest.main(verbosity=2)
