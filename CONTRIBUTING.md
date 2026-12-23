# Panduan Kontribusi (`CONTRIBUTING.md`)

## 1. Aturan Penamaan Branch
- `main`: selalu stabil dan siap dijalankan pada robot.
- `feature/<nama-fitur>`: pengembangan fitur baru secara terisolasi (mis. `feature/anti-windup`).
- `fix/<nama-bug>` atau `hotfix/<nama-masalah>`: perbaikan bug atau masalah darurat.

## 2. Format Pesan Commit (Conventional Commits)
Gunakan format `<tipe>(<lingkup>): <deskripsi singkat>`:
- `feat`: fitur baru (mis. `feat(fw): tambah anti-windup pada integrator PID`)
- `fix`: perbaikan bug (mis. `fix(fw): validasi interval waktu dt`)
- `tune`: penyesuaian parameter kendali (mis. `tune(ctrl): Kp=1.2 Ki=0.4 Kd=0.05`)
- `refactor`: perombakan kode tanpa mengubah perilaku
- `test`: penambahan atau perbaikan unit test
- `docs`: pembaruan dokumentasi
- `ci`: konfigurasi pipeline CI/CD

## 3. Prosedur Pull Request & Keselamatan Robot
Setiap perubahan wajib melalui Pull Request ke `main` dengan syarat:
1. Seluruh pemeriksaan CI (*linting*, *unit test*, dan verifikasi simulasi) berstatus **hijau**.
2. Pemeriksaan keselamatan:
   - Batas keluaran aktuator (saturasi PWM/torsi) aktif dan teruji.
   - Tidak ada potensi *integral windup* atau pembagian dengan nol (`dt <= 0`).
   - Perilaku *fail-safe* terjaga saat sensor mengalami gangguan.
