# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- Nama platform & alasan:

    Platform PaaS yang kami pilih adalah **Render**.

    Alasan kami memilih Render, yaitu:
    - Render tidak memerlukan kartu kredit dan gratis, hanya perlu daftar dengan akun GitHub.
    - Render dapat dideploy langsung dari GitHub. Caranya yaitu dengan menghubungkan repo, lalu setiap push akan otomatis memicu build dan deploy ulang, sehingga tidak perlu upload file manual atau membuka SSH. 
    - Render cocok dengan aplikasi Flask sederhana seperti FoodGo. Hanya dengan menulis Build Command (pip install -r requirements.txt) dan Start Command (gunicorn app:app), Render akan menyiapkan runtime Python dan menjalankan prosesnya.
    - Port dan HTTPS diurus oleh Render. Aplikasi hanya membaca variabel PORT, dan URL onrender.com dapat otomatis memakai HTTPS.
    - Log build dan deploy mudah dilihat karena tampil langsung di dashboard, sehingga mudah digunakan.
    - Render mendukung deploy lewat Docker.

## Kendala saat deploy
- Error build/start yang ditemui dan cara mengatasinya: ...

## Link aplikasi aktif
- ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
