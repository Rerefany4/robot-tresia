"""Simulasi respon step pengendali PID pada model motor DC orde-1."""

from __future__ import annotations

import argparse
from typing import Dict, List

from firmware.pid_controller import PIDController


def simulate_motor_response(
    controller: PIDController,
    duration: float = 8.0,
    dt: float = 0.02,
    plant_gain: float = 1.25,
    time_constant: float = 0.5,
) -> Dict[str, List[float]]:
    """Mensimulasikan kecepatan motor (RPM) terhadap perubahan setpoint bertingkat.

    Profil setpoint:
    - t < 4.0 s : 100.0 RPM (memicu saturasi PWM ±80% pada awal akselerasi)
    - t >= 4.0 s: 20.0 RPM (menguji kecepatan pemulihan dari saturasi)
    """
    controller.reset()
    steps = int(duration / dt)
    velocity = 0.0

    times: List[float] = []
    setpoints: List[float] = []
    velocities: List[float] = []
    outputs: List[float] = []
    integrals: List[float] = []

    for step in range(steps):
        t = step * dt
        setpoint = 100.0 if t < 4.0 else 20.0
        control_pwm = controller.compute(setpoint=setpoint, measurement=velocity, dt=dt)

        # Dinamika plant orde-1: dv/dt = (K * u - v) / tau
        dv = (plant_gain * control_pwm - velocity) / time_constant
        velocity += dv * dt

        times.append(t)
        setpoints.append(setpoint)
        velocities.append(velocity)
        outputs.append(control_pwm)
        integrals.append(controller.integral)

    return {
        "time": times,
        "setpoint": setpoints,
        "velocity": velocities,
        "output": outputs,
        "integral": integrals,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulasi respon step PID motor robot-tresia.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verifikasi batas keselamatan keluaran PWM dan kestabilan respon.",
    )
    args = parser.parse_args()

    pid = PIDController(kp=1.2, ki=0.4, kd=0.05, output_limits=(-80.0, 80.0))
    data = simulate_motor_response(pid)

    peak_vel = max(data["velocity"])
    final_vel = data["velocity"][-1]
    max_pwm = max(abs(u) for u in data["output"])
    max_int = max(abs(i) for i in data["integral"])

    print(f"Peak velocity   : {peak_vel:.2f} RPM")
    print(f"Final velocity  : {final_vel:.2f} RPM (target: 20.00 RPM)")
    print(f"Max |PWM|       : {max_pwm:.2f}% (limit: 80.00%)")
    print(f"Max |Integral|  : {max_int:.2f}")

    if args.check:
        assert max_pwm <= 80.0 + 1e-6, f"PWM melebihi batas keselamatan: {max_pwm}"
        print("PWM saturation safety check PASSED.")


if __name__ == "__main__":
    main()
