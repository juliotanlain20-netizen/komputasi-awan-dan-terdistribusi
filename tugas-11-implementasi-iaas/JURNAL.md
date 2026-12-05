# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan: 
Kami memilih health check agar tim dapat mengetahui saat layanan internal berhenti menerima koneksi tanpa harus memeriksanya secara manual. Dalam simulasi Docker ini, skrip memeriksa port 8080 milik server Python setiap lima detik dan mencatat hasilnya ke provision.log. Saat server dihentikan, status pada log berubah dari UP menjadi DOWN pada pemeriksaan berikutnya.

## Kendala saat build/run
- Pada awal log terdapat baris DOWN
Pada log awal terdapat satu baris DOWN sebelum baris-baris UP mulai muncul. Namun kendala ini bukan karena error pada script, saat container menyala, script menjalankan service Python dan langsung mengecek port 8080 di detik yang sama. Pada saat itu Python belum selesai menyala, jadi port belum terbuka dan health check mencatatnya sebagai DOWN. Lima detik kemudian, saat pengecekan berikutnya, port sudah terbuka dan statusnya selalu UP setelah itu. Kendala ini sebenarnya dapat dihindari dengan menambahkan `sleep 1` sebelum loop health check dimulai.

## Bukti otomasi berjalan
- Ringkasan hasil (detail lengkap di folder bukti/): 
Image dibangun dari base image Ubuntu 22.04 (bukan versi slim atau alpine) dan berhasil terbuild, seperti yang terlihat pada bukti build. Setelah itu container dijalankan dengan perintah 'docker run --rm -it --name vm-test foodgo-custom-vm'. Saat container menyala, provision.sh langsung berjalan sendiri tanpa perlu perintah tambahan. Script ini menjalankan web server sederhana di port 8080 sebagai service tiruan, lalu mengecek port tersebut setiap 5 detik. Hasil setiap pengecekan dicatat lengkap dengan waktu ke file provision.log dan ditampilkan di terminal. Pada bukti healthcheck up terlihat status UP muncul berulang setiap 5 detik, ini menandakan bahwa service dalam keadaan sehat. Untuk menguji apakah health check benar-benar bisa mendeteksi masalah, kami mematikan service dengan perintah 'docker exec vm-test pkill -f http.server'. Pada pengecekan berikutnya, script mencatat status DOWN secara otomatis tanpa kami mengubah apa pun, seperti yang terlihat pada bukti healthcheck down. 

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 30 November 2026 | Claude | Menanyakan paket apa saja yang dibutuhkan pada Dockerfile untuk skenario health check, serta fungsi setiap paket | AI mengusulkan lima paket (cron, curl, netcat-openbsd, procps, python3) beserta fungsi tiap paket untuk skenario health check | Paket yang disarankan kami cocokkan dengan perintah di provision.sh (nc, pkill, python3), lalu kami pasang pada template Dockerfile dan uji melalui docker build serta docker run. |
