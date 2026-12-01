import unittest
from datetime import datetime, timedelta, timezone
from runtime.editorial import schedule_state
class ScheduleTests(unittest.TestCase):
    def test_schedule(self):
        t=datetime(2026,12,2,12,tzinfo=timezone.utc)
        self.assertEqual(schedule_state(t,t,False),"blocked")
        self.assertEqual(schedule_state(t,t-timedelta(seconds=1),True),"waiting")
        self.assertEqual(schedule_state(t,t,True),"due")
        self.assertEqual(schedule_state(t,t+timedelta(seconds=1),True),"reschedule_required")
    def test_requires_zone(self):
        with self.assertRaises(ValueError):
            schedule_state(datetime(2026,12,2),datetime.now(timezone.utc),True)
