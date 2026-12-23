"""Pengendali PID (Proportional-Integral-Derivative) untuk kendali kecepatan motor robot."""

from typing import Optional, Tuple


class PIDController:
    """Implementasi pengendali PID diskrit dengan pembatas saturasi keluaran PWM."""

    def __init__(
        self,
        kp: float = 1.0,
        ki: float = 0.0,
        kd: float = 0.0,
        output_limits: Tuple[Optional[float], Optional[float]] = (-80.0, 80.0),
    ) -> None:
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.output_limits = output_limits
        self._integral = 0.0
        self._prev_error = 0.0

    @property
    def integral(self) -> float:
        """Mengembalikan nilai akumulator integral saat ini."""
        return self._integral

    def reset(self) -> None:
        """Mengatur ulang state internal integrator dan error sebelumnya."""
        self._integral = 0.0
        self._prev_error = 0.0

    def _clamp(self, value: float, limits: Tuple[Optional[float], Optional[float]]) -> float:
        lower, upper = limits
        if upper is not None and value > upper:
            return upper
        if lower is not None and value < lower:
            return lower
        return value

    def compute(self, setpoint: float, measurement: float, dt: float) -> float:
        """Menghitung sinyal kendali PID yang dibatasi oleh saturasi keluaran aktuator."""
        error = setpoint - measurement
        self._integral += error * dt
        derivative = (error - self._prev_error) / dt

        raw_output = (
            self.kp * error
            + self.ki * self._integral
            + self.kd * derivative
        )
        self._prev_error = error
        return self._clamp(raw_output, self.output_limits)
