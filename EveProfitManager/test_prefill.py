import unittest

from core import ABYSS, Tracker
from prefill import LatestRequest, cargo_before_text


class CargoBeforeTextTest(unittest.TestCase):
    def setUp(self):
        self.tracker = Tracker(":memory:")
        self.sid = self.tracker.start_session(ABYSS)

    def test_follows_the_latest_cargo_run_after_it_is_deleted_or_edited(self):
        self.tracker.log_cargo_run(self.sid, 100, 150, time_left=5)
        latest = self.tracker.log_cargo_run(self.sid, 150, 220.5, time_left=5)
        self.assertEqual(cargo_before_text(self.tracker, self.sid), "220.5")
        self.tracker.edit_cargo_run(latest.id, 150, 200, time_left=5)
        self.assertEqual(cargo_before_text(self.tracker, self.sid), "200")
        self.tracker.delete_run(latest.id)
        self.assertEqual(cargo_before_text(self.tracker, self.sid), "150")

    def test_is_empty_with_no_cargo_run_or_no_session(self):
        self.assertEqual(cargo_before_text(self.tracker, self.sid), "")
        self.assertEqual(cargo_before_text(self.tracker, None), "")


class LatestRequestTest(unittest.TestCase):
    def test_only_the_newest_request_is_current(self):
        gate = LatestRequest()
        first = gate.start()
        self.assertTrue(gate.is_current(first))
        second = gate.start()
        self.assertFalse(gate.is_current(first))
        self.assertTrue(gate.is_current(second))

    def test_cancel_supersedes_the_pending_request(self):
        gate = LatestRequest()
        token = gate.start()
        gate.cancel()
        self.assertFalse(gate.is_current(token))


if __name__ == "__main__":
    unittest.main()
