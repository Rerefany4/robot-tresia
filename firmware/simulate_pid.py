"""Simulasi respon step pengendali PID pada model motor DC orde-1."""

from __future__ import annotations

import argparse
from typing import Dict, List

from firmware.pid_controller import PIDController


def simulate_motor_response(
    controller: PIDController,
    duration: float = 10.0,
    dt: float = 0.02,
    plant_gain: float = 1.0,
    time_constant: float = 0.4,
) -> Dict[str, List[float]]:
    """Mensimulasikan kecepatan motor (RPM) terhadap perubahan setpoint bertingkat.

    Profil setpoint (dengan batas aman aktuator PWM ±80%, maks steady-state 80 RPM):
    - t < 4.0 s : 110.0 RPM (di atas kapasitas saturasi aktuator -> memicu windup)
    - t >= 4.0 s: 30.0 RPM (menguji kecepatan pemulihan saat setpoint diturunkan)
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
        setpoint = 110.0 if t < 4.0 else 30.0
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
        help="Verifikasi batas keselamatan PWM dan efektivitas fitur anti-windup.",
    )
    args = parser.parse_args()

    pid_no_aw = PIDController(
        kp=1.2, ki=1.0, kd=0.05, output_limits=(-80.0, 80.0), anti_windup=False
    )
    pid_aw = PIDController(
        kp=1.2, ki=1.0, kd=0.05, output_limits=(-80.0, 80.0), anti_windup=True
    )

    data_no_aw = simulate_motor_response(pid_no_aw)
    data_aw = simulate_motor_response(pid_aw)

    max_int_no_aw = max(abs(i) for i in data_no_aw["integral"])
    max_int_aw = max(abs(i) for i in data_aw["integral"])
    final_vel_no_aw = data_no_aw["velocity"][-1]
    final_vel_aw = data_aw["velocity"][-1]
    max_pwm_aw = max(abs(u) for u in data_aw["output"])

    # Evaluasi kecepatan pemulihan pada t = 5.5 s (1.5 s setelah setpoint turun ke 30 RPM)
    idx_recovery = int(5.5 / 0.02)
    vel_rec_no_aw = data_no_aw["velocity"][idx_recovery]
    vel_rec_aw = data_aw["velocity"][idx_recovery]

    print("=== Perbandingan Respon PID (Tanpa vs Dengan Anti-Windup) ===")
    print(
        f"Tanpa Anti-Windup  -> Max |Integral|: {max_int_no_aw:6.2f} | "
        f"v(5.5s): {vel_rec_no_aw:5.2f} RPM | Final: {final_vel_no_aw:5.2f} RPM"
    )
    print(
        f"Dengan Anti-Windup -> Max |Integral|: {max_int_aw:6.2f} | "
        f"v(5.5s): {vel_rec_aw:5.2f} RPM | Final: {final_vel_aw:5.2f} RPM"
    )
    print(f"Max |PWM| (Anti-Windup): {max_pwm_aw:.2f}% (limit: 80.00%)")

    if args.check:
        assert max_pwm_aw <= 80.0 + 1e-6, f"PWM melebihi batas keselamatan: {max_pwm_aw}"
        assert max_int_aw < max_int_no_aw * 0.5, (
            "Anti-windup harus menekan akumulasi integral secara signifikan."
        )
        assert abs(vel_rec_aw - 30.0) < abs(vel_rec_no_aw - 30.0), (
            "Pemulihan setpoint dengan anti-windup seharusnya lebih cepat."
        )
        print("Safety & anti-windup simulation check PASSED.")


if __name__ == "__main__":
    main()
