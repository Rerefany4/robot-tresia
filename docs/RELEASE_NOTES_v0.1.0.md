# Release Notes — `robot-tresia v0.1.0`

- **Tanggal Rilis**: 24 Desember 2026
- **Pengembang**: Tresia Gulo (NIM: `4222411017`)
- **Repositori**: https://github.com/Rerefany4/robot-tresia
- **Pull Request Utama**: [#1 — `feature/anti-windup` → `main`](https://github.com/Rerefany4/robot-tresia/pull/1) (CI Hijau: 3/3 jobs *passed*)
- **Skema Versi**: Semantic Versioning (`MAJOR=0`, `MINOR=1`, `PATCH=0` — rilis awal fitur lengkap)

## Ringkasan Perubahan
Rilis perdana `v0.1.0` menghadirkan fondasi monorepo sistem robot **AMR-Tresia** dari lapisan *hardware* hingga *high level control*, pengendali PID kecepatan motor berbahasa Python dengan proteksi *anti-windup* dan batas saturasi PWM `±80%`, rangkaian 10 unit test otomatis, serta pipeline GitHub Actions CI yang terverifikasi hijau.

## Sorotan Utama
1. **Struktur Monorepo Terstandar**: Mengikuti Contoh 5.2 Modul Week 8 lengkap dengan `.gitignore`, `.gitattributes` (Git LFS untuk `.stl`, `.dae`, `.step`), `Dockerfile`, ADR-0001, dan dokumentasi *wiring/pinout*.
2. **Pengendali PID + Anti-Windup (PR #1)**: Mengatasi *integral windup* saat aktuator jenuh; pada uji simulasi *step-down* (`110 -> 30 RPM`), puncak integral turun `71,6%` (`152,00 -> 43,21`) dan kecepatan pemulihan pada `t = 5,5 s` membaik dari `60,02 RPM` menjadi `31,00 RPM`.
3. **Otomasi Kualitas CI (`robot-ci`)**: Workflow `.github/workflows/ci.yml` memverifikasi sintaks, *linting* (`ruff`), 10/10 unit test (`unittest`), dan simulasi keselamatan secara otomatis di GitHub Actions.

## Manifes Rilis (`v0.1.0`)

| Komponen / Lapisan | Versi / Identitas | Lokasi Artefak |
| :--- | :--- | :--- |
| Monorepo Rilis | `v0.1.0` | `Rerefany4/robot-tresia` (`main`) |
| Hardware Docs & Pinout | `hw-rev-A` | `hardware/`, `docs/hardware/wiring_pinout.md` |
| Firmware PID Controller | `fw-v0.1.0` | `firmware/pid_controller.py` |
| Unit Test & SIL Sim | `test-v0.1.0` (10/10 OK) | `firmware/tests/test_pid.py`, `firmware/simulate_pid.py` |
| ROS 2 Workspace Skeleton | `ros2-v0.1.0` | `ros2_ws/src/` (4 paket) |
| Build Environment | `python:3.12-slim` | `docker/Dockerfile` |
| CI Pipeline | `robot-ci` (3/3 GREEN) | `.github/workflows/ci.yml` |
