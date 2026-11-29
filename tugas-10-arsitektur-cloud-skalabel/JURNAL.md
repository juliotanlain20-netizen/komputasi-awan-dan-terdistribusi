# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
- Kendala saat konfigurasi upstream: ...

## Hasil Load Test Horizontal (3 instance)
- Distribusi request per instance: ...

## Hasil Setelah Scale-up (4 instance)
- Distribusi request per instance: ...

## Hasil Vertical Scaling (1 instance besar)
- Latensi/kegagalan dibanding horizontal: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 28 November 2026 | Claude | Menanyakan mekanisme thundering herd, perbedaan simulasi Docker Compose dengan AWS Auto Scaling Group, serta komponen yang diperlukan agar scaling manual dapat dikembangkan menjadi scaling otomatis. | AI memberikan beberapa ide mengenai penyebab dan mekanisme thundering herd, aspek yang dapat dibandingkan antara simulasi Docker Compose dan penerapan pada AWS Auto Scaling Group, serta komponen yang berpotensi mendukung otomatisasi scaling, seperti metric collector, auto-scaler, health check, service discovery, dan template konfigurasi server. | Ide dari AI digunakan sebagai bahan pertimbangan awal dalam menentukan aspek yang relevan. Selanjutnya, ide tersebut disesuaikan dengan implementasi, hasil pengujian, dan simulasi yang dilakukan. |