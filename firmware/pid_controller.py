"""Pengendali PID (Proportional-Integral-Derivative) untuk kendali kecepatan motor robot."""

from typing import Optional, Tuple


class PIDController:
    """Implementasi pengendali PID diskrit dengan saturasi PWM dan anti-windup.

    Mekanisme anti-windup menggunakan conditional integration (integrator clamping)
    sehingga akumulator integral berhenti bertambah ketika aktuator berada dalam
    kondisi saturasi dan error masih mendorong ke arah saturasi yang sama.
    """

    def __init__(
        self,
        kp: float = 1.2,
        ki: float = 0.4,
        kd: float = 0.05,
        output_limits: Tuple[Optional[float], Optional[float]] = (-80.0, 80.0),
        anti_windup: bool = True,
        integral_limits: Tuple[Optional[float], Optional[float]] = (None, None),
    ) -> None:
        lower, upper = output_limits
        if lower is not None and upper is not None and lower > upper:
            raise ValueError("Batas bawah output_limits tidak boleh lebih besar dari batas atas.")

        i_lower, i_upper = integral_limits
        if i_lower is not None and i_upper is not None and i_lower > i_upper:
            raise ValueError("Batas bawah integral_limits tidak boleh lebih besar dari batas atas.")

        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.output_limits = output_limits
        self.anti_windup = anti_windup
        self.integral_limits = integral_limits
        self._integral = 0.0
        self._prev_error: Optional[float] = None

    @property
    def integral(self) -> float:
        """Mengembalikan nilai akumulator integral saat ini."""
        return self._integral

    def reset(self) -> None:
        """Mengatur ulang state internal integrator dan error sebelumnya."""
        self._integral = 0.0
        self._prev_error = None

    @staticmethod
    def _clamp(value: float, limits: Tuple[Optional[float], Optional[float]]) -> float:
        lower, upper = limits
        if upper is not None and value > upper:
            return upper
        if lower is not None and value < lower:
            return lower
        return value

    def compute(self, setpoint: float, measurement: float, dt: float) -> float:
        """Menghitung sinyal kendali PID dengan proteksi anti-windup dan saturasi PWM."""
        if dt <= 0.0:
            raise ValueError("Interval waktu dt harus bernilai positif (> 0).")

        error = setpoint - measurement

        if self._prev_error is None:
            derivative = 0.0
        else:
            derivative = (error - self._prev_error) / dt

        candidate_integral = self._clamp(
            self._integral + error * dt,
            self.integral_limits,
        )
        raw_output = (
            self.kp * error
            + self.ki * candidate_integral
            + self.kd * derivative
        )
        clamped_output = self._clamp(raw_output, self.output_limits)

        if self.anti_windup:
            saturated_high = raw_output > clamped_output and error > 0.0
            saturated_low = raw_output < clamped_output and error < 0.0
            if not (saturated_high or saturated_low):
                self._integral = candidate_integral
        else:
            self._integral = candidate_integral

        final_output = self._clamp(
            self.kp * error + self.ki * self._integral + self.kd * derivative,
            self.output_limits,
        )
        self._prev_error = error
        return final_output
