# Jurnal Proses — Tugas 13

## Proses audit
- Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang: ...
 
 Temuan awal: Berdasarkan pengujian bad_app.py, ditemukan bahwa aplikasi gagal melakukan pencatatan log karena menggunakan path lokal yang tidak tersedia pada komputer lain, sehingga muncul kesalahan FileNotFoundError, dan informasi kredensial database terlihat pada terminal saat aplikasi dijalankan.
 
 Temuan setelah pemeriksaan ulang: Berdasarkan pemeriksaan kode, ditemukan bahwa kredensial database, API key, dan URL pembayaran masih ditulis secara langsung (hardcoded) di dalam kode program. Selain itu, library requests belum dideklarasikan dengan versi yang terkunci pada aplikasi awal.
 
## Proses perbaikan
- Kendala saat membuat `fixed_app.py`:
Kendala yang terlihat saat pengujian adalah aplikasi tidak dapat dijalankan apabila environment variable wajib belum diatur. Untuk mengatasinya, dilakukan pengaturan DATABASE_URL, PAYMENT_API_KEY, dan PAYMENT_API_URL melalui terminal. Lokasi penyimpanan log juga diubah menggunakan LOG_PATH dengan nilai bawaan app.log agar tidak bergantung pada direktori komputer tertentu. Setelah seluruh konfigurasi wajib diatur, aplikasi berhasil dijalankan dan mencatat pesan Aplikasi dimulai pada file app.log.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 19 Desember 2026 | ChatGPT | 	Membantu memeriksa hasil perbaikan aplikasi dan menyusun laporan audit serta jurnal. | Penjelasan Factor III, hasil pengujian, ringkasan perubahan, dan draf jurnal. | Draf disusun berdasarkan kode dan bukti pengujian yang telah dibuat anggota kelompok. |
| 19 Desember 2026 | Claude | Berdasarkan kode bad_app.py berikut, hipotesis awal saya adalah faktor I (Codebase), II (Dependencies), dan III (Config) dilanggar. Berikan tanggapan kritis untuk menguji kelemahan asumsi tersebut, serta langkah verifikasi yang perlu saya lakukan tanpa memberikan daftar final pelanggaran maupun perbaikan kode. | Mengevaluasi faktor-faktor yang dilanggar pada bad_app.py dan cara memverifikasi pelanggaran pada twelve factor app. | Menguji ulang dugaan Faktor I–III lewat pengecekan dan baris kode, menetapkan klasifikasi final beserta analisisnya, lalu menyusun perbaikan kode secara mandiri. |