# Changelog

Seluruh perubahan penting pada repositori `robot-tresia` didokumentasikan pada berkas ini mengikuti standar [Semantic Versioning](https://semver.org/).

## [v0.1.0] - 2026-12-24

### Added
- Struktur monorepo `robot-tresia` lintas lapisan (*hardware*, *firmware*, *ros2_ws*, *docker*, *docs*, dan `.github/workflows`) beserta `.gitignore` dan `.gitattributes` (Git LFS).
- Pengendali kecepatan motor PID diskrit (`firmware/pid_controller.py`) dengan pembatas saturasi keluaran PWM `±80%`.
- Mekanisme *anti-windup* (*conditional integration*) melalui Pull Request #1 (`feature/anti-windup` -> `main`) yang menurunkan puncak akumulasi integral sebesar `71,6%` (`152,00` -> `43,21`) dan mempercepat pemulihan kecepatan saat *step-down*.
- Rangkaian 10 unit test otomatis (`firmware/tests/test_pid.py`) dan simulasi verifikasi keselamatan motor orde-1 (`firmware/simulate_pid.py`).
- Pipeline CI GitHub Actions (`.github/workflows/ci.yml`) terdiri atas 3 tahap *Quality Gate* (*Lint & Static Check*, *Unit Test*, dan *SIL Safety Verification*) berstatus hijau pada PR #1.

### Fixed & Refactored
- Validasi interval waktu `dt <= 0` serta batas `output_limits` / `integral_limits` untuk mencegah *division by zero* dan konfigurasi tidak valid.
- Pencegahan lonjakan derivatif (*derivative kick*) pada langkah komputasi pertama.
- Modernisasi anotasi tipe Python 3.12 (`tuple`, `dict`, `list`, `| None`) setelah *Quality Gate 1* (`ruff check`) pada GitHub Actions mendeteksi tipe `typing.*` usang.

### Tuned
- Parameter default pengendali PID disetel ke `Kp = 1.2`, `Ki = 0.4`, `Kd = 0.05`.
