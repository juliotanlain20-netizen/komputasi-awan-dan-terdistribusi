# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.

   Jawaban:


2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).

   Jawaban:

   ### Tabel 1: Tanggung Jawab Kami vs Platform (PaaS Render)

   | Aspek | Tanggung jawab kami | Tanggung jawab platform (Render) |
   |---|---|---|
   | Hardware, data center, jaringan fisik | - | Ya |
   | Sistem operasi dan patching keamanan | - | Ya |
   | Runtime Python | Memilih versi lewat konfigurasi | Menyediakan dan memasang |
   | Web server dan penerusan request | Memanggil `gunicorn app:app` | Menjalankan dan meneruskan request ke aplikasi |
   | Port dan jaringan | Membaca variabel `PORT` | Menentukan dan membuka port |
   | TLS/HTTPS | - | Menyediakan sertifikat otomatis |
   | Menjalankan ulang saat proses mati | - | Ya |
   | Kode aplikasi (`app.py`) | Ya | - |
   | Dependensi (`requirements.txt`) | Menentukan daftar dan versinya | Menginstal saat build |
   | Keamanan kode, data, dan secret | Ya | - |

   ### Tabel 2: Perbandingan IaaS dan PaaS

   | Aspek | IaaS (Tugas 11) | PaaS Render (Tugas 12) |
   |---|---|---|
   | Titik awal | VM kosong | Hanya kode dan `requirements.txt` |
   | Cara masuk ke server | SSH | Tidak ada, tidak diperlukan |
   | Cara memasang web server | Instal dan atur Nginx/Apache sendiri | Isi Start Command `gunicorn app:app` |
   | Cara mendapat HTTPS | Pasang sertifikat sendiri (mis. Certbot) dan perbarui berkala | Otomatis pada URL `onrender.com` |
   | Cara memperbarui aplikasi | Masuk server, ubah/upload, restart manual | `git push`, platform build dan deploy ulang |
   | Patching OS | Berkala, oleh kami | Diurus platform |
   | Kontrol atas lingkungan | Penuh (OS, paket, konfigurasi) | Terbatas pada yang disediakan platform |
   | Beban operasional | Tinggi | Rendah |
   | Fleksibilitas library OS khusus | Bebas | Terbatas |

   ### Kaitan dengan Shared Responsibility Model

   Dalam Shared Responsibility Model, penyedia bertanggung jawab atas keamanan dari cloud (infrastruktur yang disediakan), sedangkan pengguna bertanggung jawab atas keamanan di dalam cloud (apa yang dijalankan di atasnya). Batas antara keduanya berbeda sesuai model layanan:

   - Di **IaaS**, penyedia mengurus hardware, jaringan fisik, dan virtualisasi. Mulai dari OS ke atas menjadi tanggung jawab kami, patching OS, instalasi runtime dan web server, konfigurasi port dan firewall, sertifikat TLS, akses SSH, serta memastikan proses tetap berjalan.
   - Di **PaaS (Render)**, platform juga mengambil alih OS, runtime, web server, port, TLS, dan restart otomatis. Kami tidak lagi mengakses server (tanpa SSH). Tanggung jawab kami hanya kode aplikasi, menentukan library yang dipakai, dan menjaga keamanan data. Server diurus oleh Render.

   Meski begitu, tanggung jawab kami tidak hilang. Kode (`app.py`), daftar dependensi dan versinya (`requirements.txt`), serta pengamanan data dan secret tetap milik kami. Platform menginstal dependensi saat build, tetapi tidak memeriksa apakah library yang kami pilih rentan, dan tidak memperbaiki bug atau kerentanan di kode kami. 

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
