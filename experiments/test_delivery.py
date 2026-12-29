"""复核速度曲线、停车观测和终点评分。"""

import unittest

from delivery import DT, Result, mean_speeds, position_sensor, simulate


class DeliveryTests(unittest.TestCase):
    def test_trapezoid(self):
        speeds = list(mean_speeds(2.0))
        self.assertEqual(len(speeds), 58)
        self.assertAlmostEqual(speeds[0], 0.025)
        self.assertAlmostEqual(speeds[-1], 0.025)
        self.assertAlmostEqual(max(speeds), 0.4)
        self.assertAlmostEqual(sum(speeds) * DT, 2.0)

    def test_triangle_and_partial_final_step(self):
        for length, count in [(0, 0), (0.02, 4), (0.2, 13), (0.32, 16)]:
            with self.subTest(length=length):
                speeds = list(mean_speeds(length))
                self.assertEqual(len(speeds), count)
                self.assertAlmostEqual(sum(speeds) * DT, length)
                self.assertTrue(all(0 <= v <= 0.4 + 1e-12 for v in speeds))

    def test_slip_is_invisible_to_odometry(self):
        ideal = simulate(1.0)
        slip = simulate(0.9)
        self.assertTrue(ideal.success)
        self.assertAlmostEqual(ideal.truth, 2.0)
        self.assertAlmostEqual(slip.estimate, ideal.estimate)
        self.assertAlmostEqual(slip.error, 0.2)
        self.assertEqual(slip.retries, 0)
        self.assertFalse(slip.success)

    def test_position_corrections(self):
        observations = []

        def record(truth):
            observations.append(position_sensor(truth))
            return observations[-1]

        result = simulate(0.9, record)
        self.assertEqual([round(x, 6) for x in observations], [1.8, 1.98, 1.998])
        self.assertEqual(result.retries, 2)
        self.assertAlmostEqual(result.estimate, result.truth)
        self.assertAlmostEqual(result.error, 0.002)
        self.assertTrue(result.success)

    def test_planner_uses_measurement_even_when_wrong(self):
        result = simulate(0.9, lambda truth: 2.0)
        self.assertEqual(result.retries, 0)
        self.assertAlmostEqual(result.truth, 1.8)
        self.assertFalse(result.success)

    def test_retry_cap(self):
        result = simulate(0.5, position_sensor)
        self.assertEqual(result.retries, 2)
        self.assertAlmostEqual(result.error, 0.25)
        self.assertFalse(result.success)

    def test_centimetre_boundary(self):
        self.assertTrue(Result(2.0, 1.99, 0).success)
        self.assertFalse(Result(2.0, 2.0101, 0).success)


if __name__ == "__main__":
    unittest.main()
