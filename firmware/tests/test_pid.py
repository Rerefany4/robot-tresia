"""Unit test untuk modul pengendali PID (firmware/pid_controller.py)."""

import unittest

from firmware.pid_controller import PIDController


class TestPIDController(unittest.TestCase):
    """Pengujian terisolasi fungsi-fungsi dasar pengendali PID."""

    def test_proportional_response(self) -> None:
        pid = PIDController(kp=2.0, ki=0.0, kd=0.0, output_limits=(-80.0, 80.0))
        output = pid.compute(setpoint=10.0, measurement=4.0, dt=0.1)
        self.assertAlmostEqual(output, 12.0, places=5)

    def test_integral_accumulation(self) -> None:
        pid = PIDController(kp=0.0, ki=1.0, kd=0.0, output_limits=(-80.0, 80.0))
        out1 = pid.compute(setpoint=10.0, measurement=0.0, dt=0.5)
        out2 = pid.compute(setpoint=10.0, measurement=0.0, dt=0.5)
        self.assertAlmostEqual(out1, 5.0, places=5)
        self.assertAlmostEqual(out2, 10.0, places=5)

    def test_derivative_no_initial_kick_and_responds_on_second_step(self) -> None:
        pid = PIDController(kp=0.0, ki=0.0, kd=1.0, output_limits=(-80.0, 80.0))
        out1 = pid.compute(setpoint=10.0, measurement=0.0, dt=0.1)
        out2 = pid.compute(setpoint=10.0, measurement=5.0, dt=0.1)
        self.assertAlmostEqual(out1, 0.0, places=5)
        self.assertAlmostEqual(out2, -50.0, places=5)

    def test_output_saturation_clamping(self) -> None:
        pid = PIDController(kp=10.0, ki=0.0, kd=0.0, output_limits=(-80.0, 80.0))
        self.assertEqual(pid.compute(setpoint=50.0, measurement=0.0, dt=0.1), 80.0)
        self.assertEqual(pid.compute(setpoint=-50.0, measurement=0.0, dt=0.1), -80.0)

    def test_invalid_dt_raises_value_error(self) -> None:
        pid = PIDController()
        with self.assertRaises(ValueError):
            pid.compute(setpoint=10.0, measurement=0.0, dt=0.0)
        with self.assertRaises(ValueError):
            pid.compute(setpoint=10.0, measurement=0.0, dt=-0.05)

    def test_invalid_output_limits_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            PIDController(output_limits=(80.0, -80.0))

    def test_reset_clears_internal_state(self) -> None:
        pid = PIDController(kp=1.0, ki=2.0, kd=0.5, output_limits=(-80.0, 80.0))
        pid.compute(setpoint=10.0, measurement=0.0, dt=0.2)
        self.assertNotEqual(pid.integral, 0.0)
        pid.reset()
        self.assertEqual(pid.integral, 0.0)


if __name__ == "__main__":
    unittest.main()
