# Tugas 13 (Pekan 13) — SaaS & Twelve-Factor App

Audit ini membandingkan `app/bad_app.py` dengan versi perbaikannya, `app/fixed_app.py`. Pada pengujian awal, aplikasi menampilkan kredensial database di terminal dan gagal mencatat log karena folder tujuan tidak tersedia. Setelah perbaikan, aplikasi berhasil menulis log tanpa menampilkan kredensial database.

## Ringkasan hasil audit

| Faktor | Hasil audit dan perbaikan |
|---|---|
| I — Codebase | Kode awal disimpan sebagai bukti. Versi perbaikan dapat digunakan di lingkungan berbeda dengan mengganti konfigurasi tanpa mengedit kode. Riwayat commit perlu diperiksa di repositori Git karena tidak disertakan dalam ZIP. |
| II — Dependencies | Aplikasi awal menggunakan pustaka `requests` tanpa mencantumkan versinya. File `app/requirements.txt` kini menetapkan `requests==2.34.2` beserta versi pustaka pendukungnya. |
| III — Config | Kredensial database, kunci API, dan alamat layanan pembayaran yang sebelumnya ditulis langsung di kode kini dibaca dari variabel lingkungan. Lokasi log dapat diatur melalui `LOG_PATH` atau menggunakan `app.log` di direktori kerja. |

## Hasil pengujian

- **Tanpa konfigurasi wajib**, `fixed_app.py` berhenti dan menampilkan nama variabel yang belum diatur.
- **Setelah `DATABASE_URL`, `PAYMENT_API_KEY`, dan `PAYMENT_API_URL` diatur**, program berhasil menulis pesan `Aplikasi dimulai` ke `app.log`.
