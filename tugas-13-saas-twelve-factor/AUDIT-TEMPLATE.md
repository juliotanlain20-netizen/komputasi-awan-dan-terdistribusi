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

**Temuan 1:** [kredensial/endpoint apa yang hardcoded?]
**Perbaikan 1:** [bagaimana caranya lewat environment variable]

**Temuan 2:** [path lokal apa yang hardcoded?]
**Perbaikan 2:** [...]

## Ringkasan Perubahan di `fixed_app.py`

[Daftar singkat semua perubahan dibanding `bad_app.py`]
