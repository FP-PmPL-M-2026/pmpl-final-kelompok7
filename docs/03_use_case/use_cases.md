# 03. USE CASE — Proyek Akhir Pengembangan Perangkat Lunak

## 1. Diagram Use Case

![Diagram Use Case AntiNgaret](use_case_diagram.png)

## 2. Penjelasan Diagram

Diagram Use Case AntiNgaret menggambarkan hubungan antara aktor Mahasiswa dengan sembilan fungsi yang disediakan oleh sistem. Kotak besar menunjukkan batas sistem AntiNgaret, sedangkan setiap oval menunjukkan satu Use Case. Garis penghubung menunjukkan bahwa Mahasiswa dapat berinteraksi langsung dengan fungsi tersebut.

Sembilan Use Case pada diagram adalah:

1. **UC1 — Menambahkan Tugas atau Kegiatan:** Mahasiswa mencatat tugas atau kegiatan baru beserta nama atau judulnya.
2. **UC2 — Menampilkan Daftar Tugas dan Kegiatan:** Mahasiswa melihat seluruh tugas dan kegiatan yang tersimpan, termasuk informasi waktu yang tersedia.
3. **UC3 — Mengubah Informasi Tugas atau Kegiatan:** Mahasiswa memperbarui informasi catatan yang telah dibuat.
4. **UC4 — Menghapus Tugas atau Kegiatan:** Mahasiswa menghapus catatan yang tidak lagi diperlukan.
5. **UC5 — Mengubah Status Penyelesaian:** Mahasiswa mengubah status tugas atau kegiatan menjadi belum selesai atau selesai.
6. **UC6 — Menampilkan Daftar Berdasarkan Status Penyelesaian:** Mahasiswa melihat catatan berdasarkan status penyelesaiannya.
7. **UC7 — Menetapkan Tanggal Tenggat Tugas dan Kegiatan:** Mahasiswa menetapkan tanggal tenggat pada catatan tugas atau kegiatan.
8. **UC8 — Mengurutkan Daftar Berdasarkan Waktu:** Mahasiswa melihat daftar tugas dan kegiatan berdasarkan urutan waktu.
9. **UC9 — Mengidentifikasi Tugas Terlambat:** Mahasiswa melihat tugas yang telah melewati tanggal tenggat dan masih berstatus belum selesai.

## 3. Identifikasi Aktor

### Mahasiswa

Mahasiswa merupakan satu-satunya aktor yang berinteraksi langsung dengan sistem AntiNgaret. Aktor ini menggunakan aplikasi untuk mengelola tugas dan kegiatan, mulai dari menambahkan, melihat, mengubah, dan menghapus catatan hingga mengelola status penyelesaian serta informasi waktunya.

## 4. Deskripsi Use Case

### UC1 — Menambahkan Tugas atau Kegiatan

- **Requirement Terkait:** R1, R2
- **Aktor:** Mahasiswa
- **Deskripsi Fungsi:** Memungkinkan mahasiswa menambahkan tugas atau kegiatan baru ke dalam sistem.
- **Kapabilitas:**
    - Memilih jenis catatan berupa tugas atau kegiatan.
    - Memasukkan nama atau judul tugas maupun kegiatan.
    - Menyimpan catatan baru ke dalam sistem.
- **Prakondisi:** Aplikasi sedang berjalan.
- **Alur Utama:**
    1. Mahasiswa memilih fungsi penambahan.
    2. Sistem meminta jenis catatan.
    3. Mahasiswa memilih tugas atau kegiatan.
    4. Sistem meminta nama atau judul.
    5. Mahasiswa memasukkan nama atau judul.
    6. Sistem menyimpan catatan dan menampilkan konfirmasi.
- **Alur Alternatif/Pengecualian:**
    - Jika jenis catatan tidak valid atau nama tidak diisi, sistem menampilkan pesan kesalahan dan meminta masukan diperbaiki.
    - Jika penyimpanan gagal, sistem menampilkan pesan kegagalan.
- **Pascakondisi:** Catatan baru tersimpan.

### UC2 — Menampilkan Daftar Tugas dan Kegiatan

- **Requirement Terkait:** R3, R9
- **Aktor:** Mahasiswa
- **Deskripsi Fungsi:** Memungkinkan mahasiswa melihat seluruh tugas dan kegiatan dalam satu daftar terpadu beserta informasi waktunya.
- **Kapabilitas:**
    - Menampilkan nama atau judul.
    - Menampilkan tenggat tugas.
    - Menampilkan jadwal pelaksanaan kegiatan yang tersedia.
- **Prakondisi:** Aplikasi sedang berjalan.
- **Alur Utama:**
    1. Mahasiswa memilih fungsi penampilan daftar.
    2. Sistem mengambil catatan yang tersimpan.
    3. Sistem menampilkan seluruh tugas dan kegiatan beserta informasi waktu yang tersedia.
- **Alur Alternatif/Pengecualian:**
    - Jika belum ada catatan, sistem menyampaikan bahwa daftar masih kosong.
    - Jika data tidak dapat dibaca, sistem menampilkan pesan kegagalan.
- **Pascakondisi:** Daftar ditampilkan tanpa mengubah data.

### UC3 — Mengubah Informasi Tugas atau Kegiatan

- **Requirement Terkait:** R4
- **Aktor:** Mahasiswa
- **Deskripsi Fungsi:** Memungkinkan mahasiswa mengubah informasi tugas atau kegiatan yang telah dicatat.
- **Kapabilitas:**
    - Memilih catatan.
    - Memasukkan perubahan informasi.
    - Menyimpan informasi terbaru.
- **Prakondisi:** Aplikasi berjalan dan setidaknya satu catatan tersedia.
- **Alur Utama:**
    1. Mahasiswa memilih fungsi perubahan.
    2. Sistem menampilkan catatan yang tersedia.
    3. Mahasiswa memilih catatan.
    4. Sistem meminta informasi yang akan diperbarui.
    5. Mahasiswa memasukkan perubahan.
    6. Sistem menyimpan perubahan dan menampilkan konfirmasi.
- **Alur Alternatif/Pengecualian:**
    - Jika catatan tidak ditemukan atau masukan tidak valid, sistem menampilkan pesan kesalahan.
    - Jika penyimpanan gagal, sistem menyampaikan kegagalan perubahan.
- **Pascakondisi:** Informasi catatan diperbarui.

### UC4 — Menghapus Tugas atau Kegiatan

- **Requirement Terkait:** R4
- **Aktor:** Mahasiswa
- **Deskripsi Fungsi:** Memungkinkan mahasiswa menghapus tugas atau kegiatan yang telah dicatat.
- **Kapabilitas:**
    - Menampilkan catatan.
    - Memilih catatan.
    - Menghapus catatan terpilih.
- **Prakondisi:** Aplikasi berjalan dan setidaknya satu catatan tersedia.
- **Alur Utama:**
    1. Mahasiswa memilih fungsi penghapusan.
    2. Sistem menampilkan catatan.
    3. Mahasiswa memilih catatan yang akan dihapus.
    4. Sistem menghapus catatan dan menampilkan konfirmasi.
- **Alur Alternatif/Pengecualian:**
    - Jika catatan tidak ditemukan atau penghapusan gagal, sistem menampilkan pesan yang sesuai.
- **Pascakondisi:** Catatan terpilih tidak lagi tersimpan.

### UC5 — Mengubah Status Penyelesaian

- **Requirement Terkait:** R5, R6
- **Aktor:** Mahasiswa
- **Deskripsi Fungsi:** Memungkinkan mahasiswa mengubah status tugas atau kegiatan menjadi belum selesai atau selesai.
- **Kapabilitas:**
    - Memilih catatan.
    - Memilih status penyelesaian.
    - Menyimpan perubahan status.
- **Prakondisi:** Aplikasi berjalan dan setidaknya satu catatan tersedia.
- **Alur Utama:**
    1. Mahasiswa memilih fungsi perubahan status.
    2. Sistem menampilkan daftar catatan.
    3. Mahasiswa memilih catatan.
    4. Sistem menampilkan pilihan belum selesai dan selesai.
    5. Mahasiswa memilih status.
    6. Sistem menyimpan status dan menampilkan konfirmasi.
- **Alur Alternatif/Pengecualian:**
    - Jika catatan tidak ditemukan atau status tidak valid, sistem menampilkan pesan kesalahan.
    - Jika perubahan gagal disimpan, sistem menampilkan pesan kegagalan.
- **Pascakondisi:** Status catatan diperbarui.

### UC6 — Menampilkan Daftar Berdasarkan Status Penyelesaian

- **Requirement Terkait:** R7
- **Aktor:** Mahasiswa
- **Deskripsi Fungsi:** Memungkinkan mahasiswa menampilkan tugas dan kegiatan berdasarkan status penyelesaiannya.
- **Kapabilitas:**
    - Memilih status belum selesai atau selesai.
    - Melihat catatan yang sesuai dengan status pilihan.
- **Prakondisi:** Aplikasi sedang berjalan.
- **Alur Utama:**
    1. Mahasiswa memilih fungsi penyaringan status.
    2. Sistem menampilkan pilihan status.
    3. Mahasiswa memilih status.
    4. Sistem menampilkan catatan dengan status yang dipilih.
- **Alur Alternatif/Pengecualian:**
    - Jika tidak ada catatan yang sesuai, sistem menyampaikan bahwa catatan tidak ditemukan.
    - Jika pilihan tidak valid, sistem meminta pilihan diulangi.
- **Pascakondisi:** Daftar sesuai status ditampilkan tanpa mengubah data.

### UC7 — Menetapkan Tanggal Tenggat Tugas dan Kegiatan

- **Requirement Terkait:** R8
- **Aktor:** Mahasiswa
- **Deskripsi Fungsi:** Memungkinkan mahasiswa menetapkan tanggal tenggat pada tugas atau kegiatan yang telah dicatat.
- **Kapabilitas:**
    - Memilih catatan.
    - Memasukkan tanggal tenggat.
    - Memvalidasi dan menyimpan tanggal.
- **Prakondisi:** Aplikasi berjalan dan setidaknya satu catatan tersedia.
- **Alur Utama:**
    1. Mahasiswa memilih fungsi penetapan tanggal tenggat.
    2. Sistem menampilkan daftar catatan.
    3. Mahasiswa memilih catatan.
    4. Sistem meminta tanggal tenggat.
    5. Mahasiswa memasukkan tanggal.
    6. Sistem memvalidasi dan menyimpan tanggal.
    7. Sistem menampilkan konfirmasi.
- **Alur Alternatif/Pengecualian:**
    - Jika catatan tidak ditemukan atau format tanggal tidak valid, sistem menampilkan pesan kesalahan.
    - Jika penyimpanan gagal, sistem menampilkan pesan kegagalan.
- **Pascakondisi:** Tanggal tenggat tersimpan pada catatan terpilih.

### UC8 — Mengurutkan Daftar Berdasarkan Waktu

- **Requirement Terkait:** R10
- **Aktor:** Mahasiswa
- **Deskripsi Fungsi:** Memungkinkan mahasiswa menampilkan tugas dan kegiatan berdasarkan urutan waktu yang telah ditentukan.
- **Kapabilitas:**
    - Mengurutkan tugas berdasarkan tanggal tenggat.
    - Mengurutkan kegiatan berdasarkan informasi waktu pelaksanaan.
- **Prakondisi:** Aplikasi berjalan dan terdapat catatan dengan informasi waktu.
- **Alur Utama:**
    1. Mahasiswa memilih fungsi pengurutan berdasarkan waktu.
    2. Sistem mengambil catatan beserta informasi waktunya.
    3. Sistem mengurutkan catatan dari waktu paling awal hingga paling akhir.
    4. Sistem menampilkan daftar terurut.
- **Alur Alternatif/Pengecualian:**
    - Jika tidak ada catatan dengan informasi waktu atau terdapat data waktu yang tidak valid, sistem menampilkan informasi bahwa pengurutan tidak dapat dilakukan secara lengkap.
- **Pascakondisi:** Daftar terurut ditampilkan tanpa mengubah data.

### UC9 — Mengidentifikasi Tugas Terlambat

- **Requirement Terkait:** R11
- **Aktor:** Mahasiswa
- **Deskripsi Fungsi:** Memungkinkan mahasiswa mengetahui tugas yang telah melewati tanggal tenggat dan masih berstatus belum selesai.
- **Kapabilitas:**
    - Memeriksa tanggal tenggat setiap tugas.
    - Memeriksa status penyelesaian setiap tugas.
    - Mengidentifikasi dan menampilkan tugas yang memenuhi kondisi terlambat.
- **Prakondisi:** Aplikasi berjalan dan terdapat tugas dengan informasi tenggat serta status penyelesaian.
- **Alur Utama:**
    1. Mahasiswa memilih fungsi identifikasi tugas terlambat.
    2. Sistem memeriksa tanggal tenggat setiap tugas.
    3. Sistem memeriksa status penyelesaian setiap tugas.
    4. Sistem mengidentifikasi tugas yang melewati tenggat dan belum selesai.
    5. Sistem menampilkan daftar tugas terlambat.
- **Alur Alternatif/Pengecualian:**
    - Jika tidak ada tugas yang terlambat, sistem menampilkan informasi bahwa tidak terdapat tugas terlambat.
    - Catatan yang tidak memiliki tanggal tenggat atau status yang diperlukan tidak dikategorikan sebagai tugas terlambat.
- **Pascakondisi:** Informasi tugas terlambat ditampilkan jika ditemukan.

## 5. Matriks Keterlacakan (Traceability)

| ID Requirement | Pernyataan Requirement Singkat                                    | ID Use Case yang Memenuhi |
| -------------- | ----------------------------------------------------------------- | ------------------------- |
| R1             | Menambahkan tugas atau kegiatan baru.                             | UC1                       |
| R2             | Menyimpan nama atau judul tugas dan kegiatan.                     | UC1                       |
| R3             | Menampilkan seluruh tugas dan kegiatan dalam satu daftar terpadu. | UC2                       |
| R4             | Mengubah atau menghapus informasi tugas dan kegiatan.             | UC3, UC4                  |
| R5             | Menyediakan status belum selesai dan selesai.                     | UC5                       |
| R6             | Mengubah status penyelesaian tugas atau kegiatan.                 | UC5                       |
| R7             | Menampilkan daftar berdasarkan status penyelesaian.               | UC6                       |
| R8             | Menetapkan tanggal tenggat pada tugas dan kegiatan.               | UC7                       |
| R9             | Menampilkan tenggat tugas dan jadwal pelaksanaan kegiatan.        | UC2                       |
| R10            | Menampilkan daftar berdasarkan urutan waktu.                      | UC8                       |
| R11            | Mengidentifikasi tugas yang melewati tenggat dan belum selesai.   | UC9                       |

## 6. Catatan Akhir

R8 menyebutkan penetapan tanggal tenggat pada tugas dan kegiatan, sedangkan R9 membedakan tenggat tugas dengan jadwal pelaksanaan kegiatan. Perbedaan pengertian informasi waktu untuk kegiatan perlu diselaraskan sebelum tahap Design agar tidak menimbulkan ketidakjelasan pada tahap perancangan.
