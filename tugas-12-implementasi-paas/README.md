# Tugas 12 (Pekan 12) — Implementasi PaaS

## Link aplikasi aktif

- Halaman utama: https://juliotan.pythonanywhere.com/
- Health check: https://juliotan.pythonanywhere.com/health

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.

   Jawaban:
   - Halaman utama: https://juliotan.pythonanywhere.com/
   - Health check: https://juliotan.pythonanywhere.com/health

2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).

   Jawaban:

   ### Tabel 1: Tanggung Jawab Kami vs Platform (PaaS PythonAnywhere)

   | Aspek | Tanggung jawab kami | Tanggung jawab platform (PythonAnywhere) |
   |---|---|---|
   | Hardware, data center, jaringan fisik | Tidak ada | Ya |
   | Sistem operasi dan patching keamanan | Tidak ada | Ya |
   | Runtime Python | Memilih versi saat membuat web app | Menyediakan dan memasang Python |
   | Web server dan penerusan request | Menulis file WSGI yang mengimpor `app` | Menjalankan web server dan meneruskan request ke aplikasi |
   | Port dan jaringan | Tidak ada | Menentukan dan membuka port |
   | TLS/HTTPS | Tidak ada | Menyediakan HTTPS otomatis di `pythonanywhere.com` |
   | Kode aplikasi (`app.py`) | Ya | Tidak ada |
   | Dependensi (`requirements.txt`) | Menentukan daftar dan menginstal sendiri lewat `pip` di Bash console | Menyediakan lingkungan Python |
   | Memperbarui aplikasi | `git pull` di console, lalu klik Reload di tab Web | Tidak ada |
   | Perpanjangan masa aktif (akun gratis) | Menekan tombol perpanjangan di tab Web secara berkala | Menonaktifkan aplikasi jika tidak diperpanjang |
   | Keamanan kode, data, dan secret | Ya | Tidak ada |

   ### Tabel 2: Perbandingan IaaS dan PaaS

   | Aspek | IaaS | PaaS PythonAnywhere |
   |---|---|---|
   | Titik awal | VM kosong | Hanya kode dan `requirements.txt` |
   | Cara masuk ke server | SSH | Tidak ada, memakai Bash console di browser  |
   | Cara memasang web server | Instal dan atur Nginx/Apache sendiri | Atur file WSGI di tab Web |
   | Cara mendapat HTTPS | Pasang sertifikat sendiri (mis. Certbot) dan perbarui berkala | Otomatis pada URL `pythonanywhere.com |
   | Cara memperbarui aplikasi | Masuk server, ubah/upload, restart manual | `git pull` di console, lalu klik Reload |
   | Patching OS | Berkala, oleh kami | Diurus platform |
   | Kontrol atas lingkungan | Penuh (OS, paket, konfigurasi) | Terbatas pada yang disediakan platform |
   | Beban operasional | Tinggi | Rendah |
   | Fleksibilitas library OS khusus | Bebas | Terbatas |

   ### Kaitan dengan Shared Responsibility Model

   Dalam Shared Responsibility Model, penyedia bertanggung jawab atas keamanan dari cloud (infrastruktur yang disediakan), sedangkan pengguna bertanggung jawab atas keamanan di dalam cloud (apa yang dijalankan di atasnya). Batas antara keduanya berbeda sesuai model layanan:

   - Di **IaaS**, penyedia mengurus hardware, jaringan fisik, dan virtualisasi. Mulai dari OS ke atas menjadi tanggung jawab kami, patching OS, instalasi runtime dan web server, konfigurasi port dan firewall, sertifikat TLS, akses SSH, serta memastikan proses tetap berjalan.
   - Di **PaaS (PythonAnywhere)**, platform juga mengambil alih OS, runtime, web server, port, dan HTTPS. Kami tidak mengakses server lewat SSH. Tugas kami tinggal menulis kode, menentukan dan menginstal library yang dipakai, mengatur file WSGI, dan menjaga keamanan data. Urusan server diurus oleh PythonAnywhere.

   Meski begitu, tanggung jawab kami tidak hilang. Kode (`app.py`), daftar dependensi dan versinya (`requirements.txt`), serta pengamanan data dan secret tetap milik kami. Platform tidak memeriksa apakah library yang kami pilih rentan, dan tidak memperbaiki bug atau kerentanan di kode kami. 

3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

   Jawaban:
   Jika aplikasi kami membutuhkan library sistem operasi khusus yang tidak didukung oleh platform PaaS seperti PythonAnywhere, aplikasi dapat gagal dijalankan atau beberapa fiturnya tidak berfungsi. Hal ini terjadi karena kami memiliki keterbatasan akses untuk menginstal paket dan mengubah konfigurasi sistem operasi yang dikelola oleh penyedia layanan.

   Dalam kondisi tersebut, penggunaan kontainer custom lebih tepat apabila kebutuhan aplikasi dapat dipenuhi dengan memasang paket tambahan. Seperti pada Tugas 11, kami menggunakan Ubuntu 22.04 sebagai base image dan menginstal beberapa paket melalui Dockerfile, salah satunya `netcat-openbsd` agar skrip `provision.sh` dapat memeriksa status port 8080 setiap lima detik.

   Namun, apabila aplikasi membutuhkan driver perangkat keras khusus atau modifikasi kernel, penggunaan VM pada IaaS lebih tepat karena VM memiliki kernel sendiri, sedangkan kontainer Docker berbagi kernel dengan host. IaaS memberikan kebebasan yang lebih besar dalam mengatur lingkungan server, tetapi kami juga harus bertanggung jawab atas instalasi, konfigurasi, pemeliharaan, dan pembaruan keamanan sistem operasi.

## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.
