
# 01. PLAN — Proyek Akhir Pengembangan Perangkat Lunak

**Nama aplikasi:** AntiNgaret  
**Jenis aplikasi:** Command Line Interface (CLI)  
**Bahasa pemrograman:** Python  
**Metode pengembangan:** Waterfall  
**Anggota tim:**
1. Kun Maliki Zurama Danusugondo
2. Raffa Satria Sujarwanto

## 1. Deskripsi Aplikasi

AntiNgaret adalah aplikasi berbasis *Command Line Interface* (CLI) yang dikembangkan menggunakan bahasa pemrograman Python. Aplikasi ini ditujukan bagi mahasiswa yang membutuhkan sarana untuk mengelola daftar tugas dan kegiatan perkuliahan maupun aktivitas lainnya. Secara umum, AntiNgaret dirancang untuk membantu pengguna mencatat dan mengorganisasikan berbagai tanggung jawab agar aktivitas sehari-hari dapat dikelola dengan lebih teratur.

## 2. Latar Belakang Permasalahan

Mahasiswa menjalani berbagai kegiatan dalam kehidupan akademik maupun di luar perkuliahan. Tanggung jawab tersebut dapat mencakup penyelesaian tugas, persiapan ujian, kegiatan organisasi, pekerjaan kelompok, serta aktivitas pribadi. Beragamnya kegiatan yang harus dijalankan membuat mahasiswa perlu mengelola informasi mengenai tanggung jawab dan waktu penyelesaiannya secara teratur.

Permasalahan dapat muncul ketika informasi mengenai tugas dan kegiatan tersebar di berbagai media pencatatan atau hanya disimpan dalam ingatan. Tanpa pengelolaan yang teratur, mahasiswa dapat mengalami kesulitan dalam mengingat seluruh tanggung jawab, menentukan hal yang perlu diprioritaskan, dan memantau pekerjaan yang belum diselesaikan. Kondisi tersebut berpotensi menyebabkan jadwal kegiatan saling bertumpukan, tugas terlambat diselesaikan, atau tanggung jawab tertentu terlewat. Pada akhirnya, keadaan ini dapat mengganggu kelancaran aktivitas akademik dan pengelolaan waktu mahasiswa.

Berdasarkan permasalahan tersebut, diperlukan sarana pencatatan yang dapat membantu mahasiswa mengorganisasikan tugas dan kegiatan dalam satu tempat. Proyek ini mengusulkan AntiNgaret sebagai aplikasi CLI yang dikembangkan menggunakan Python. Pendekatan CLI dipilih karena menyediakan bentuk interaksi berbasis teks yang sederhana dan sesuai dengan ruang lingkup proyek pembelajaran pengembangan perangkat lunak. Selain itu, pendekatan ini memungkinkan tim berfokus pada proses pengembangan aplikasi dan pengelolaan data tanpa perlu mengembangkan antarmuka grafis.

Dengan demikian, AntiNgaret diharapkan dapat menjadi sarana sederhana yang membantu mahasiswa mengelola tanggung jawabnya secara lebih teratur. Pengembangan aplikasi ini juga menjadi penerapan tahapan pengembangan perangkat lunak secara sistematis melalui metode Waterfall.

## 3. Metode Pengembangan dan Langkah-langkahnya

### 3.1 Metode Waterfall

Metode Waterfall merupakan metode pengembangan perangkat lunak yang membagi proses pengembangan ke dalam sejumlah tahapan yang dilaksanakan secara berurutan. Setiap tahap menghasilkan keluaran yang menjadi dasar untuk melanjutkan ke tahap berikutnya. Secara umum, tahapan tersebut dimulai dari perencanaan, dilanjutkan dengan analisis, pemodelan, perancangan, implementasi, dan pengujian.

Metode Waterfall dipilih untuk proyek AntiNgaret karena alur pengerjaannya terstruktur dan memiliki keluaran yang jelas pada setiap tahap. Struktur tersebut dapat membantu tim yang terdiri atas dua orang dalam membagi serta memantau proses pengerjaan proyek. Selain itu, urutan tahapannya sesuai untuk mendokumentasikan proses pengembangan aplikasi sebagai bagian dari proyek akhir mata kuliah Pengembangan Perangkat Lunak.

Kelebihan Waterfall adalah alur kerja yang sistematis, tahapan yang mudah dipahami, serta dokumentasi dan hasil kerja yang dapat ditinjau pada setiap tahap. Namun, metode ini juga memiliki keterbatasan. Perubahan terhadap hasil tahap sebelumnya dapat memengaruhi tahapan berikutnya dan menyebabkan pengerjaan ulang. Selain itu, karena implementasi dan pengujian dilakukan setelah tahap-tahap sebelumnya, masalah tertentu mungkin baru diketahui pada tahap akhir. Oleh sebab itu, hasil setiap tahap perlu ditinjau sebelum tim melanjutkan ke tahap berikutnya.

### 3.2 Langkah-langkah Pengerjaan

Pengembangan AntiNgaret direncanakan melalui enam langkah berikut.

| No | Langkah | Tujuan | Aktivitas Utama | Output/Deliverable | Penanggung Jawab |
|---:|---|---|---|---|---|
| 1 | Plan | Menetapkan gambaran umum proyek, permasalahan yang melatarbelakangi pengembangan, serta pendekatan pengerjaan. | Menyusun deskripsi aplikasi, menguraikan latar belakang permasalahan, dan menetapkan metode serta urutan tahapan pengembangan. | Dokumen Plan yang memuat gambaran umum proyek dan rencana tahapan pengembangan. | Raffa Satria Sujarwanto | 
| 2 | Requirement | Memahami kebutuhan dan harapan pengguna sebagai dasar pengembangan aplikasi. | Mengidentifikasi, menganalisis, mengklarifikasi, dan mendokumentasikan kebutuhan pengguna serta batasan proyek. | Dokumen Requirement yang telah ditinjau oleh tim. | Raffa Satria Sujarwanto | 
| 3 | Use Case | Menggambarkan hubungan dan interaksi antara pengguna dengan aplikasi. | Menentukan aktor yang terlibat dan menyusun skenario interaksi yang menggambarkan penggunaan aplikasi. | Dokumen Use Case yang menggambarkan interaksi pengguna dengan aplikasi. | Raffa Satria Sujarwanto | 
| 4 | Design | Menyusun rancangan sebagai pedoman sebelum aplikasi diimplementasikan. | Merancang struktur aplikasi, alur interaksi, dan representasi data berdasarkan hasil tahap sebelumnya. | Dokumen Design sebagai acuan pelaksanaan implementasi. | Kun Maliki Z.D. | 
| 5 | Code | Mewujudkan rancangan aplikasi menjadi perangkat lunak yang dapat dijalankan. | Mengimplementasikan rancangan menggunakan bahasa pemrograman Python dan mengintegrasikan bagian-bagian aplikasi. | Kode sumber dan versi awal aplikasi AntiNgaret yang dapat dijalankan. | Kun Maliki Z.D. | 
| 6 | Testing | Memeriksa kesesuaian aplikasi terhadap hasil analisis dan menemukan kesalahan yang perlu diperbaiki. | Menjalankan pengujian, mencatat hasil, mengidentifikasi kesalahan, dan melakukan perbaikan yang diperlukan. | Hasil pengujian dan versi aplikasi yang telah diperbaiki berdasarkan temuan pengujian. | Kun Maliki Z.D. dan Raffa Satria Sujarwanto |

### 3.3 Jadwal Pengerjaan

Jadwal berikut merupakan realisasi pengerjaan yang disusun berdasarkan riwayat commit pada repository. Hari ke-1 adalah 7 Desember 2026, yaitu saat repository mulai diisi.

| Hari ke- | Tanggal | Langkah | Output |
|---:|---|---|---|
| 1–6 | 7–12 Desember 2026 | Plan | `01_Plan.md` |
| 3–7 | 9–13 Desember 2026 | Requirement | `02_Requirements.md` |
| 7 | 13 Desember 2026 | Use Case | `03_use_case/use_cases.md` dan `use_case_diagram.png` |
| 8 | 14 Desember 2026 | Design | `04_Design.md` |
| 9 | 15 Desember 2026 | Code | `src/antingaret.py` |
| 9–10 | 15–16 Desember 2026 | Testing | `05_Testing.md` dan `src/test_antingaret.py` |
| 10 | 16 Desember 2026 | Dokumentasi dan perapian repository | `README.md` dan struktur folder `docs/` serta `src/` |

Draf awal Requirement mulai disusun pada 9 Desember 2026, sebelum dokumen Plan selesai diperbarui pada 12 Desember 2026. Oleh karena itu, waktu kedua langkah tersebut saling beririsan.
