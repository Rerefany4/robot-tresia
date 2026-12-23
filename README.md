# robot-tresia

Repositori monorepo pengembangan sistem robot **AMR-Tresia** dari lapisan *hardware*, *low level control*, *mid level control*, hingga *high level control* — disusun sebagai Tugas Praktikum Pendahuluan Week 8 (*Version Control System dan DevOps untuk Robotika*).

- **Pengembang**: Tresia Gulo (NIM: `4222411017`)
- **Email**: `tresia0409@gmail.com`
- **Mata Kuliah**: Version Control dan DevOps untuk Robotika — Program Studi Teknik Robotika

## Struktur Monorepo

```text
robot-tresia/
├── hardware/                 # Skematik KiCad, BOM, tautan CAD
├── firmware/                 # Low level: pengendali PID motor & unit test
├── ros2_ws/src/
│   ├── robot_description/    # URDF/Xacro, mesh 3D (dikelola Git LFS)
│   ├── robot_control/        # ros2_control, hardware interface
│   ├── robot_navigation/     # Nav2, SLAM
│   └── robot_perception/     # Deteksi objek, AI
├── docker/                   # Lingkungan build yang reproducible
├── docs/                     # Arsitektur, ADR, diagram wiring & pinout
└── .github/workflows/        # Pipeline CI/CD (linting, unit test, simulasi)
```

## Menjalankan Pengujian Secara Lokal

```bash
python -m unittest discover -s firmware/tests -v
python firmware/simulate_pid.py --check
```

## Standar Pengembangan

Lihat [CONTRIBUTING.md](CONTRIBUTING.md) untuk konvensi penamaan *branch*, format *Conventional Commits*, serta daftar periksa keselamatan (*safety review checklist*) sebelum *merge*.
