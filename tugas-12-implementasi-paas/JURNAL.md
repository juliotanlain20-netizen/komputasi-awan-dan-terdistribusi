# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- Nama platform & alasan:

    - Nama platform: **PythonAnywhere**
    - Paket layanan: **Beginner (Free)**

    Alasan pemilihan platform:
    - Tersedia paket gratis tanpa perlu memasukkan informasi kartu kredit.
    - Mendukung pengembangan dan deployment aplikasi berbasis Python dengan framework Flask.
    - Menyediakan runtime Python sehingga tidak perlu melakukan instalasi Python secara manual pada server.
    - Memungkinkan pengelolaan source code secara langsung melalui dashboard.
    - Menyediakan konfigurasi WSGI untuk menjalankan aplikasi Flask.
    - Menyediakan domain publik dengan dukungan HTTPS.
    - Menyediakan access log, server log, dan error log untuk memantau aplikasi.

## Kendala saat deploy
- Error build/start yang ditemui dan cara mengatasinya: ...
    - Kendala awal: Render meminta verifikasi kartu pembayaran meskipun
    paket Free ($0/bulan) telah dipilih. Verifikasi tersebut memerlukan
    otorisasi sementara sebesar US$1.
    - Dampak: Proses deployment melalui Render tidak dilanjutkan karena
    kelompok memilih untuk tidak memasukkan informasi kartu pembayaran.
    - Solusi: Beralih menggunakan PythonAnywhere dengan paket Beginner
    yang mendukung deployment aplikasi Flask secara gratis.
    - Penyesuaian: Memindahkan isi kode app.py ke flask_app.py pada
    PythonAnywhere dan melakukan reload melalui dashboard Web.
    - Hasil pengujian: Halaman utama dan endpoint /health berhasil
    diakses melalui URL publik dengan status HTTP 200.

## Link aplikasi aktif
- Halaman utama: https://juliotan.pythonanywhere.com/
- Health check: https://juliotan.pythonanywhere.com/health

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 23/12/2026 | ChatGPT | Bagaimana langkah deployment Flask menggunakan PaaS dan mengatasi kendala verifikasi kartu? | Brainstorming alternatif platform, panduan deployment, pengecekan endpoint, dan masukan untuk jurnal. | menerapkan saran yang sesuai dengan kondisi aplikasi dan melakukan deployment secara mandiri. |
| 20/12/2026 | Claude | Apa perbedaan PaaS dan IaaS, dan siapa yang bertanggung jawab atas apa di masing-masing? | Di IaaS pengguna mengurus OS ke atas, di PaaS tanggung jawab menyempit ke kode, dependensi, dan data. AI juga memberi analogi dan contoh aspek pembanding (OS, web server, port, TLS, SSH). | Daftar aspek dipakai sebagai bahan brainstorming, lalu saya susun menjadi tabel. |