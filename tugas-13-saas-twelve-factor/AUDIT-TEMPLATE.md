# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** June

## Factor I — Codebase

**Temuan:** `bad_app.py` membuat satu codebase tidak bisa dipakai di banyak deploy tanpa diedit. Baris 17 menulis `LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"`, yaitu path milik laptop satu developer. Di server atau laptop anggota lain, kode ini gagal dengan `FileNotFoundError`. Kredensial produksi yang tertanam di kode (baris 14 dan 15) juga berarti deploy staging dan produksi tidak bisa memakai kode yang sama. Selain itu, kunci live sudah masuk ke version control sehingga nilainya masih tersimpan di riwayat git, dan kunci tersebut harus diganti (di-rotate).

**Perbaikan:** 
- Path log tidak lagi ditulis langsung di kode. Sebelumnya, baris 17 pada bad_app.py berisi LOG_PATH = "/Users/developer-a/foodgo/logs/app.log". Sekarang, path dibaca lewat os.environ.get("LOG_PATH", "app.log"), yaitu dari environment variable LOG_PATH. Jika variabel tersebut tidak diset, program memakai app.log, sehingga dapat digunakan di komputer mana pun, dan di server lokasinya bisa diatur tanpa mengubah kode.
- Kredensial tidak lagi tertulis di kode. DATABASE_URL, PAYMENT_API_KEY, dan URL payment gateway kini dibaca dari environment variable. Dengan begitu, kode yang sama bisa dipakai di laptop, staging, dan produksi, cukup dengan mengganti nilai variabelnya. Hal ini mendukung tujuan Factor I, yaitu satu codebase yang bisa berjalan di banyak deploy tanpa diedit.

## Factor II — Dependencies

**Temuan:** Baris 12 pada bad_app.py memakai import requests, tetapi package requests tidak dideklarasikan di file dependency mana pun, dan tidak ada requirements.txt sama sekali. Akibatnya, di komputer atau server baru program gagal dengan ModuleNotFoundError. Walaupun package sudah terpasang, versinya bisa berbeda dari laptop developer sehingga cara kerja tidak konsisten. Hal ini melanggar Factor II, yang meminta dependency dideklarasikan secara eksplisit dan tidak diasumsikan 'sudah ada' di sistem.

**Perbaikan:** 
Dibuat virtual environment (python -m venv venv) agar dependency terisolasi dari Python global. Package requests dipasang di dalamnya, lalu daftar paket beserta versi pastinya disimpan ke app/requirements.txt dengan pip freeze. Dengan isi:

```
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
requests==2.34.2
urllib3==2.8.1
```

Semua baris memakai == sehingga versinya terkunci, termasuk dependency turunan dari requests. Di komputer lain, dependency yang sama dipasang dengan pip install -r app/requirements.txt.

## Factor III — Config

**Temuan 1:** Pada file bad_app.py, terdapat beberapa konfigurasi yang ditulis secara langsung (hardcoded) di dalam kode program, yaitu DATABASE_URL yang berisi alamat database, username, dan password, PAYMENT_API_KEY yang berisi kunci autentikasi pembayaran, serta alamat API pembayaran https://api.paymentgateway.example.com/v1/notify. Hal ini dapat menimbulkan risiko keamanan karena kredensial tersebut dapat diketahui dan disalahgunakan oleh pihak yang tidak berwenang apabila kode diunggah ke repository publik. Selain itu, ketika aplikasi dipindahkan dari lingkungan pengembangan ke lingkungan produksi, developer harus mengubah konfigurasi secara langsung di dalam kode program.

**Perbaikan 1:** Pada file fixed_app.py, konfigurasi database, kunci API, dan alamat API pembayaran dipindahkan ke environment variable menggunakan modul os. Konfigurasi tersebut dibaca melalui fungsi ambil_config() menggunakan DATABASE_URL, PAYMENT_API_KEY, dan PAYMENT_API_URL. Apabila salah satu konfigurasi wajib belum tersedia, program akan berhenti dan menampilkan pesan kesalahan yang menunjukkan konfigurasi yang belum diatur. Dengan cara ini, risiko kebocoran kredensial melalui repository dapat dikurangi dan konfigurasi aplikasi dapat disesuaikan dengan lingkungan yang berbeda tanpa harus mengubah kode program.

**Temuan 2:** Pada file bad_app.py, lokasi penyimpanan file log ditentukan secara langsung menggunakan path /Users/developer-a/foodgo/logs/app.log. Lokasi tersebut bergantung pada struktur direktori komputer developer tertentu sehingga belum tentu tersedia pada komputer lain. Berdasarkan hasil pengujian, aplikasi mengalami kesalahan FileNotFoundError karena direktori yang digunakan untuk menyimpan file log tidak ditemukan. Akibatnya, proses pencatatan log gagal dan program berhenti berjalan.

**Perbaikan 2:** Pada file fixed_app.py, lokasi penyimpanan file log diatur melalui environment variable LOG_PATH menggunakan os.environ.get("LOG_PATH", "app.log"). Apabila LOG_PATH tidak diatur, aplikasi akan menggunakan app.log sebagai file log bawaan pada direktori kerja saat program dijalankan. Dengan cara ini, aplikasi tidak lagi bergantung pada struktur direktori komputer developer tertentu. Berdasarkan hasil pengujian setelah konfigurasi wajib diatur, aplikasi berhasil dijalankan dan menghasilkan file app.log yang berisi pesan Aplikasi dimulai.

## Ringkasan Perubahan di `fixed_app.py`

[Daftar singkat semua perubahan dibanding `bad_app.py`]
1. Menambahkan modul os dan sys untuk membaca konfigurasi dan menghentikan program apabila konfigurasi belum lengkap.
2. Menambahkan fungsi ambil_config() untuk membaca dan mengelola konfigurasi aplikasi.
3. Memindahkan konfigurasi database, kunci API, dan alamat API pembayaran ke environment variable.
4. Menambahkan validasi untuk memastikan seluruh konfigurasi wajib telah tersedia sebelum aplikasi dijalankan.
5. Mengubah lokasi penyimpanan log menggunakan LOG_PATH dengan nilai bawaan app.log.
6. Menambahkan parameter config pada fungsi kirim_notifikasi_pembayaran() dan catat_log().
7. Menambahkan timeout selama 10 detik pada permintaan API pembayaran untuk mencegah waktu tunggu yang terlalu lama.
8. Menghilangkan tampilan URL database yang mengandung informasi sensitif pada terminal.
