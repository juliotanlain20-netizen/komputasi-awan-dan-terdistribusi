# Tugas 10 (Pekan 10) — Arsitektur Cloud yang Skalabel

**Materi terkait:** Workload Distribution, Resource Pooling, Dynamic/Horizontal/Vertical Scalability, Load Balancing.

## Studi Kasus

Situs web tiket konser "TicketGo" **mogok total** karena tidak mampu menangani lonjakan **1 juta pengguna dalam 1 menit** saat penjualan tiket dibuka (fenomena *thundering herd*). Server tunggal mereka kehabisan koneksi dan CPU 100% dalam hitungan detik.

## Tugas Kelompok

Simulasikan (di laptop, memakai Docker Compose) sebuah arsitektur dengan **Load Balancer** di depan **beberapa instance aplikasi identik**, lalu buktikan dengan load test sederhana bahwa distribusi beban benar-benar terjadi.

### Yang Sudah Disediakan

- `app/app.py` — skeleton server HTTP super sederhana yang mengembalikan ID instance-nya sendiri (supaya kalian bisa melihat request mana ditangani instance mana).
- `nginx/nginx.conf` — skeleton konfigurasi Nginx sebagai Load Balancer, dengan 3 backend (`app1`, `app2`, `app3`).
- `docker-compose.yml` — skeleton yang menjalankan 3 instance `app` + 1 `nginx` sebagai LB.
- `load_test.py` — skeleton script pengirim request konkuren untuk menguji distribusi beban.

### Langkah Kerja

1. Lengkapi `# TODO` di `app/app.py` (kembalikan `INSTANCE_ID` dari environment variable di response).
2. Lengkapi `# TODO` di `nginx/nginx.conf` (buat `upstream` block berisi 3 backend, gunakan di `proxy_pass`).
3. Jalankan:
   ```bash
   docker compose up --build
   ```
4. Lengkapi `load_test.py` untuk mengirim **N request konkuren** (mis. 300 request, 30 thread) ke `http://localhost:8080/`, lalu hitung berapa kali masing-masing instance (`app1`/`app2`/`app3`) menangani request — buktikan beban **terdistribusi**, bukan selalu ke satu instance saja.
5. **Simulasikan scale-up manual**: tambah 1 instance lagi (`app4`) di `docker-compose.yml` + `nginx.conf`, restart, ulangi load test, bandingkan distribusi beban.
6. **Simulasikan Vertical Scaling** untuk perbandingan: jalankan **1 instance saja** tapi beri batas resource lebih besar (`docker run --cpus=2 --memory=1g ...` atau field `deploy.resources` di compose), lakukan load test yang sama, catat latensi/kegagalan dibanding skenario horizontal 3 instance.

## Analisis yang Wajib Ditulis di `README.md`

1. Bukti distribusi beban (angka request per instance) dari load test horizontal.

   Jawaban:

   Parameter: 300 request, 30 thread, target https://localhost:8080/.
   | Skenario | app1 | app2 | app3 | app4 | Gagal | Waktu | Throughput | Perkiraan latensi rata-rata |
   |---|---|---|---|---|---|---|---|---|
   | Horizontal 3 instance | 100 | 100 | 100 | - | 0 | 1,25s | 240req/s | ±125ms |
   | Horizontal 4 instance | 75 | 75 | 75 | 75 | 0 | 0,82s | 366req/s | ±82ms |
   | Vertical1 instance (2 CPU, 1 GB) | 300 | - | - | - | 0 | 1,92s | 156req/s | ±192ms |
   
   Throughput = 300 : waktu total.
   Latensi = 30 × waktu total : 300.

   Dari 300 request, Nginx membagi beban secara merata. Dengan 3 instance, masing-masing menerima 100 request. Lalu setelah app4 ditambahkan, masing-masing menerima 75. Pembagian ini dapat merata karena Nginx memakai algoritma round-robin secara default, jadi request pertama ke app1, kedua ke app2, ketiga ke app3, lalu kembali ke app1, dan seterusnya, tanpa mempertimbangkan seberapa sibuk tiap instance. Karena semua instance identik dan beban tiap request sama (50ms), pembagian dapat menghasilkan angka yang rata. Sebagai pembanding, di skenario vertical seluruh 300 request ditangani oleh satu instance. Perbedaan ini menunjukkan bahwa pembagian sebelumnya benar-benar dilakukan oleh load balancer. 

2. Perbandingan hasil **Horizontal Scaling (3-4 instance kecil)** vs **Vertical Scaling (1 instance besar)** — mana yang lebih tangguh untuk skenario *thundering herd* seperti TicketGo, dan kenapa.

   Jawaban:

   Dari simulasi yang dilakukan dengan beban yang sama (300 request, 30 thread), 3 instance selesai dalam 1,25 detik dan 4 instance dalam 0,82 detik, sedangkan 1 instance besar (2 CPU, 1 GB) butuh 1,92 detik. Artinya, sekitar 1,5 kali lebih lambat dari 3 instance dan 2,3 kali lebih lambat dari 4 instance. Saat instance ditambah dari 3 ke 4, kapasitas layanan naik dari 240 ke 366 request per detik. Jadi, resource yang lebih besar di satu instance tidak mengalahkan beberapa instance kecil, dan setiap instance yang ditambahkan mempercepat penyelesaian. Tidak ada request yang gagal, jadi pada skala 300 request, perbedaannya hanya ada pada kecepatannya.

   Dari dugaan kami, satu instance besar tidak lebih cepat karena app.py hanya satu program Python. Meskipun diberi jatah 2 CPU, program tersebut tetap mengerjakan request dengan kemampuan yang hampir sama seperti sebelumnya, karena Python pada dasarnya tidak memakai banyak inti CPU sekaligus dalam satu program. Pada horizontal, ada 3-4 program terpisah yang masing-masing mengerjakan sebagian request pada waktu yang sama, sehingga semuanya selesai lebih cepat. 

   Horizontal lebih tangguh untuk TicketGo, karena
   - *Kapasitas bisa terus ditambah.* Vertical punya batas atas, satu mesin sebesar apa pun punya batas koneksi dan CPU. Lonjakan TicketGo (1 juta pengguna dalam 1 menit, sekitar 16.700 request per detik) jauh melampaui kemampuan satu server. Sedangkan horizontal bisa ditambah selama masih ada mesin. 
   - *Tidak bergantung pada satu server saja.* Pada vertical, kalau satu-satunya instance jatuh, seluruh layanan mati, seperti yang terjadi pada TicketGo. Pada horizontal, instance lain tetap melayani. 
   - *Beban tersebar saat lonjakan.* Pada thundering herd, permasalahan yang terjadi adalah koneksi dan CPU habis di satu tempat. Load balancer membagi lonjakan ke banyak instance, sehingga tidak ada satu server yang menanggung semuanya.

   Jadi, horizontal scaling lebih tangguh untuk skenario seperti TicketGo.

3. Jelaskan **keterbatasan simulasi ini** dibanding *auto-scaling* cloud sungguhan (mis. AWS Auto Scaling Group): di sini kalian menambah instance **manual**, sedangkan cloud asli menambah/mengurangi instance **otomatis berdasarkan metrik** (CPU, jumlah request) tanpa campur tangan manusia. Jelaskan komponen apa yang dibutuhkan agar proses manual kalian bisa jadi otomatis (mis. metric collector + auto-scaler + health check).

   Jawaban:

   Simulasi pada kasus ini menunjukkan hasil dari scaling, yaitu beban terbagi rata ke beberapa instance, tapi tidak prosesnya. Saat menambah app4, kami mengedit docker-compose.yml dan nginx.conf secara manual, lalu menjalankan ulang. Di AWS Auto Scaling Group, langkah tersebut dapat berjalan sendiri berdasarkan metrik seperti CPU atau jumlah request. Instance juga dikurangi secara otomatis ketika beban sudah turun, sehingga biayanya tidak terbuang. Pada simulasi ini, tidak ada pemantauan beban dan tidak ada mekanisme untuk mengurangi instance. Perbandingan lengkapnya sebagai berikut.

   | Aspek | Simulasi | AWS Auto Scaling Group |
   |---|---|---|
   | Menambah instance | Manual, edit compose dan nginx.conf lalu restart | Otomatis saat metrik melewati ambang batas |
   | Mengurangi instance | Tidak ada, instance tetap jalan walau beban turun | Otomatis saat beban turun, sehingga biaya hemat |
   | Pemantauan beban | Tidak ada, beban hanya diketahui dari load test | Metrik dikumpulkan terus-menerus |
   | Pendaftaran backend | Ditulis tetap di nginx.conf | Instance baru otomatis terdaftar di load balancer |
   | Instance rusak | Tidak diuji, tidak ada penggantian otomatis | Health check mendeteksi dan menggantinya |
   | Infrastruktur | Semua container di satu laptop, berbagi CPU dan RAM | Banyak mesin atau VM, tersebar di beberapa Availability Zone |
   | Pembaruan konfigurasi | Restart Nginx membuat layanan terputus sebentar | Instance baru masuk tanpa downtime |
   | Skala beban | 300 request | Ribuan sampai jutaan request |

   Dari tabel tersebut terlihat bahwa keterbatasan terbesar simulasi ada pada tiga hal. Pertama, tidak ada otomatisasi sama sekali, baik untuk menambah maupun mengurangi instance. Kedua, menambah instance di satu laptop tidak benar-benar menambah sumber daya fisik, karena semua container berebut CPU dan RAM yang sama, sehingga hasilnya hanya menggambarkan tren. Ketiga, kegagalan tidak diuji, misalnya mematikan satu instance, sehingga kemampuan bertahan saat ada yang rusak belum terbukti.

   Agar proses manual ini menjadi otomatis, dibutuhkan beberapa komponen yang masing-masing menggantikan satu langkah yang saat ini dikerjakan secara manual:
   - Metric collector, misalnya Prometheus dengan cAdvisor atau CloudWatch. Komponen ini mencatat CPU, memori, dan jumlah request tiap instance secara berkala, menggantikan langkah melihat bahwa beban sedang tinggi.
   - Auto-scaler, misalnya scaling policy di AWS atau Horizontal Pod Autoscaler di Kubernetes. Auto-scaler membandingkan metrik dengan aturan, misalnya CPU di atas 70% selama satu menit berarti tambah satu instance, lalu membuat atau menghapus instance. Ini menggantikan langkah memutuskan dan menambah app4 sendiri.
   - Health check, yaitu pemeriksaan rutin ke tiap instance. Instance yang tidak sehat tidak lagi menerima request dan diganti dengan yang baru. Ini menutup kekurangan simulasi yang tidak punya penanganan instance mati.
   - Service discovery atau load balancer dinamis, misalnya target group di AWS Elastic Load Balancer, agar instance baru langsung terdaftar sebagai backend tanpa mengedit nginx.conf.
   - Image atau template seragam. Agar instance baru identik dengan yang lama, simulasi saat ini memakai Dockerfile, sedangkan AWS memakai AMI dan launch template.
   - Batas minimum, maksimum, dan cooldown. Batas minimum menjaga layanan tetap hidup, batas maksimum mengendalikan biaya, dan cooldown mencegah jumlah instance naik-turun terus.

## Struktur Submission

```
tugas-10-arsitektur-cloud-skalabel/
├── README.md
├── JURNAL.md
├── docker-compose.yml
├── app/
│   └── app.py
├── nginx/
│   └── nginx.conf
├── load_test.py
└── bukti/          # Output load test (horizontal vs vertical), screenshot docker compose ps
```

## Rubrik Penilaian (Tugas 10)

| Komponen | Bobot | Kriteria |
|---|---|---|
| LB & multi-instance berjalan | 30% | Nginx berhasil mendistribusikan request ke ≥3 instance berbeda |
| Load test & bukti distribusi | 25% | Angka konkret request per instance, bukan klaim tanpa data |
| Analisis Horizontal vs Vertical | 25% | Perbandingan berbasis hasil eksperimen sendiri, bukan teori generik |
| Analisis keterbatasan vs auto-scaling nyata | 10% | Paham perbedaan simulasi manual vs mekanisme otomatis di cloud asli |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum load balancing ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py`, `nginx/nginx.conf`, atau `load_test.py`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib mencatat apa yang terjadi jika satu instance `app` dimatikan saat load test berjalan (jalankan skenario ini dan catat hasilnya, jangan cuma diklaim tanpa data).
