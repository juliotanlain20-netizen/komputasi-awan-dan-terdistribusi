# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
- Kendala saat konfigurasi upstream: Awalnya Docker Engine belum berjalan sehingga Docker Compose tidak dapat dijalankan. Setelah Docker Desktop aktif, konfigurasi Nginx berhasil menggunakan upstream dengan tiga backend, kemudian ditambahkan app4 untuk simulasi scale-up. Load Balancer berhasil mendistribusikan request ke seluruh instance

## Hasil Load Test Horizontal (3 instance)
- Distribusi request per instance: 
 - app1: 100 request
  - app2: 100 request
  - app3: 100 request
- Total request: 300
- Concurrency: 30
- Waktu pengujian: 1,25 detik
- Tidak ditemukan request yang gagal.

## Hasil Setelah Scale-up (4 instance)
- Distribusi request per instance: ...
 - app1: 75 request
  - app2: 75 request
  - app3: 75 request
  - app4: 75 request
- Total request: 300
- Concurrency: 30
- Waktu pengujian: 0,82 detik
- Tidak ditemukan request yang gagal.
## Hasil Vertical Scaling (1 instance besar)
- Latensi/kegagalan dibanding horizontal: 
- Konfigurasi resource: 2 CPU dan RAM 1 GB.
- Distribusi request:
  - app1: 300 request
- Waktu pengujian: 1,92 detik.
- Tidak ditemukan request yang gagal.
- Dibandingkan horizontal scaling, vertical scaling membutuhkan waktu lebih lama. Pada pengujian ini, horizontal scaling dengan 4 instance memberikan waktu penyelesaian tercepat karena beban dibagi ke beberapa instance.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 28 November 2026 | Claude | Menanyakan mekanisme thundering herd, perbedaan simulasi Docker Compose dengan AWS Auto Scaling Group, serta komponen yang diperlukan agar scaling manual dapat dikembangkan menjadi scaling otomatis. | AI memberikan beberapa ide mengenai penyebab dan mekanisme thundering herd, aspek yang dapat dibandingkan antara simulasi Docker Compose dan penerapan pada AWS Auto Scaling Group, serta komponen yang berpotensi mendukung otomatisasi scaling, seperti metric collector, auto-scaler, health check, service discovery, dan template konfigurasi server. | Ide dari AI digunakan sebagai bahan pertimbangan awal dalam menentukan aspek yang relevan. Selanjutnya, ide tersebut disesuaikan dengan implementasi, hasil pengujian, dan simulasi yang dilakukan. |
| 28 November 2026 | ChatGpt|menanyakan penjelasan mengenai load balancer dan contoh implementasi dan apa sih bedanya Nginx & multi-instance,Load Test Horizontal,Vertical Scaling |AI memberikan gambaran mengenai cara kerja load balancer dalam membagi request ke beberapa instance, penggunaan Nginx sebagai load balancer, serta perbedaan penambahan jumlah instance pada horizontal scaling dan peningkatan kapasitas resource pada vertical scaling.|Penjelasan AI digunakan sebagai referensi awal untuk memahami konsep sebelum melakukan konfigurasi dan pengujian secara mandiri. Hasil pengujian dan analisis disusun berdasarkan praktik serta data yang diperoleh sendiri. |
