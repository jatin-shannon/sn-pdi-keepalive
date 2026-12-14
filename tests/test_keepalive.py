import unittest
from unittest.mock import Mock, patch

from servicenow_keepalive import run_once


class RunOnceTests(unittest.TestCase):
    @patch("servicenow_keepalive.ping", return_value=True)
    def test_successful_ping_returns_true(self, ping):
        self.assertTrue(run_once(Mock()))
        ping.assert_called_once()

    @patch("servicenow_keepalive.time.sleep")
    @patch("servicenow_keepalive.ping", side_effect=[False, True])
    @patch("servicenow_keepalive.wake_instance", return_value=True)
    def test_successful_wake_returns_true(self, wake_instance, ping, sleep):
        self.assertTrue(run_once(Mock()))
        wake_instance.assert_called_once()
        self.assertEqual(ping.call_count, 2)

    @patch("servicenow_keepalive.ping", return_value=False)
    @patch("servicenow_keepalive.wake_instance", return_value=False)
    def test_failed_ping_and_wake_returns_false(self, wake_instance, ping):
        self.assertFalse(run_once(Mock()))
        wake_instance.assert_called_once()
        ping.assert_called_once()


if __name__ == "__main__":
    unittest.main()
