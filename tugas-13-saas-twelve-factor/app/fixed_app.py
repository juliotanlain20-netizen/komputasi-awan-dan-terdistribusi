"""
fixed_app.py adalah versi perbaikan dari bad_app.py (twelve factor app)

Ringkasan perbaikan yang dilakukan:
- Factor II  : dependency (requests) dideklarasikan di requirements.txt dengan versi terkunci.
- Factor III : semua config (database, API key, URL gateway, path log) dibaca dari environment variable.
- Factor I   : tidak ada lagi path milik satu developer, sehingga codebase yang sama bisa dipakai di banyak deploy (lokal, staging, produksi) tanpa diedit.
"""

import os # digunakan untuk membaca environtment variable lewat os.environ
import sys # digunakan untuk menghentikan program dengan pesan error lewat sys.exit
import requests # dideklarasikan di requirements.txt dengan versi terkunci

def ambil_config():
    """Membaca konfigurasi dari environment """
    wajib = ["DATABASE_URL", "PAYMENT_API_KEY", "PAYMENT_API_URL"] # variabel yang harus ada
    hilang = [nama for nama in wajib if not os.environ.get(nama)] # digunakan untuk menampung daftar env var wajib yang belum diset (atau ksoong)

    if hilang: #jika ada env var yang kurang (masuk 'hilang'), program berhenti dgn pesan yang menyebut nama var
        sys.exit(f"ERROR: environment variable wajib belum diset: {', '.join(hilang)}")

    return { # jika lengkap, return dictionary config
        "database_url": os.environ["DATABASE_URL"], # [Factor III] Kredensial database dibaca dari env var, bukan ditulis di kode.
        "payment_api_key": os.environ["PAYMENT_API_KEY"], # [Factor III] API key produksi dibaca dari env var, bukan ditulis di kode.
        "payment_api_url": os.environ["PAYMENT_API_URL"], # [Factor III] URL gateway dibaca dari env var agar bisa beda per lingkungan.
        "log_path": os.environ.get("LOG_PATH", "app.log"), # [Factor I dan III] Path log dari env var dengan default relatif, tanpa path milik developer.
    }


def kirim_notifikasi_pembayaran(config, user_id, jumlah): # Config diterima sebagai parameter, bukan dibaca dari variabel global
    """Kirim notifikasi ke payment gateway eksternal."""

    response = requests.post(
        # URL dari env var, tidak ditulis langsung di kode.
        config["payment_api_url"],

        # API key diambil dari config, bukan dari konstanta di kode.
        headers={"Authorization": f"Bearer {config['payment_api_key']}"},

        # Payload permintaan, tidak berubah dari versi lama.
        json={"user_id": user_id, "jumlah": jumlah},

        timeout=10, # Timeout agar request tidak menggantung bila server tujuan tidak merespons
    )
    return response.status_code


def catat_log(config, pesan): # menerima config dari luar
    """Tulis pesan ke file log."""

    with open(config["log_path"], "a") as f: # [Factor I] path tidak lagi milik 1 developer dan dapat diatur lewar env var LOG_PATH
        f.write(pesan + "\n")


if __name__ == "__main__":
    config = ambil_config() # validasi
    print("Menghubungkan ke database...")
    catat_log(config, "Aplikasi dimulai")