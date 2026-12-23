# Lapisan Low Level Control (`firmware/`)

Direktori ini berisi perangkat lunak kendali tingkat rendah (*low level control*) untuk pengendalian kecepatan motor menggunakan algoritma **PID** (*Proportional-Integral-Derivative*) beserta unit test dan skrip simulasi respon *step*.

- `pid_controller.py`: implementasi pengendali PID dengan batas saturasi PWM dan fitur *anti-windup*.
- `simulate_pid.py`: simulasi respon motor orde-1 untuk memverifikasi kinerja tuning dan *anti-windup*.
- `tests/test_pid.py`: rangkaian unit test otomatis.
