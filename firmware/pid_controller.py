"""Pengendali PID (Proportional-Integral-Derivative) untuk kendali kecepatan motor robot."""


class PIDController:
    """Implementasi pengendali PID diskrit dasar untuk aktuator motor."""

    def __init__(self, kp: float = 1.0, ki: float = 0.0, kd: float = 0.0) -> None:
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self._integral = 0.0
        self._prev_error = 0.0

    def reset(self) -> None:
        """Mengatur ulang state internal integrator dan error sebelumnya."""
        self._integral = 0.0
        self._prev_error = 0.0

    def compute(self, setpoint: float, measurement: float, dt: float) -> float:
        """Menghitung sinyal kendali PID berdasarkan setpoint dan hasil ukur sensor."""
        error = setpoint - measurement
        self._integral += error * dt
        derivative = (error - self._prev_error) / dt

        output = (
            self.kp * error
            + self.ki * self._integral
            + self.kd * derivative
        )
        self._prev_error = error
        return output
