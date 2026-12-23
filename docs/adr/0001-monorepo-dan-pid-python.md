# ADR-0001: Struktur Monorepo dan Implementasi PID Berbasis Python

- **Tanggal**: 2026-12-24
- **Status**: Diterima
- **Penulis**: Tresia Gulo (NIM: 4222411017)

## Konteks
Pengembangan awal sistem robot membutuhkan sinkronisasi lintas lapisan (*hardware*, *firmware*, *mid level*, *high level*) yang mudah ditelusuri dalam satu riwayat *commit* serta pengujian otomatis yang cepat pada pipeline CI.

## Keputusan
1. Menggunakan struktur **monorepo** sesuai Contoh 5.2 Modul Week 8 agar seluruh artefak tersinkron dalam satu *commit* dan satu *tag* rilis.
2. Mengimplementasikan modul prototipe pengendali PID pada `firmware/pid_controller.py` menggunakan Python 3 agar mudah diuji dengan unit test standar dan simulasi respon *step* pada GitHub Actions.

## Konsekuensi
- Pengembang dapat merekonstruksi lingkungan pengujian hanya dengan `git clone` dan satu perintah uji.
- Pada tahap integrasi ke mikrokontroler (STM32/ESP32), logika PID yang telah terverifikasi di Python menjadi acuan langsung untuk portingan C/C++.
