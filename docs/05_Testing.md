# 06. TESTING — EVALUASI PROGRAM

# 1. Evaluasi Pemenuhan Requirement

Pemeriksaan ini bertujuan untuk mengetahui apakah setiap kebutuhan telah diimplementasikan dalam program serta mengidentifikasi fungsi yang bertanggung jawab dalam memenuhi kebutuhan tersebut.

Keterangan status:

- **Terpenuhi:** Fungsi yang dibutuhkan telah tersedia dalam implementasi.
- **Sebagian:** Fungsi telah tersedia, tetapi masih terdapat bagian requirement yang belum terpenuhi.
- **Tidak Terpenuhi:** Fungsi yang dibutuhkan belum tersedia dalam implementasi.

### Tabel Evaluasi Pemenuhan Requirement

| ID Requirement | Pernyataan Requirement Singkat | Fungsi/File yang Memenuhi | Status | Catatan |
|---|---|---|---|---|
| R1 | Sistem menyediakan kemampuan untuk menambahkan tugas atau kegiatan baru. | `add_item()` pada `antingaret.py` | Terpenuhi | Fungsi menerima jenis dan judul, kemudian menambahkan catatan baru ke dalam data. Sistem juga memvalidasi jenis catatan yang diperbolehkan. |
| R2 | Sistem menyimpan nama atau judul setiap tugas dan kegiatan. | `add_item()`, `save_data()`, dan `load_data()` pada `antingaret.py` | Terpenuhi | Judul disimpan pada atribut `judul` dan data dipersistenkan dalam berkas `antingaret.json`. |
| R3 | Sistem menampilkan seluruh tugas dan kegiatan dalam satu daftar terpadu. | `list_items()`, `format_rows()`, dan `numbered()` pada `antingaret.py` | Terpenuhi | Seluruh catatan, baik tugas maupun kegiatan, ditampilkan dalam satu daftar. |
| R4 | Sistem menyediakan kemampuan mengubah atau menghapus informasi tugas dan kegiatan. | `edit_item()`, `delete_item()`, dan `get_index()` pada `antingaret.py` | Terpenuhi | Pengguna dapat mengubah judul maupun menghapus catatan berdasarkan nomor catatan. |
| R5 | Sistem menyediakan dua status penyelesaian, yaitu belum selesai dan selesai. | `STATUS`, `parse_status()`, `set_status()`, dan `format_item()` pada `antingaret.py` | Terpenuhi | Sistem menggunakan status `belum` dan `selesai`, yang disimpan sebagai nilai Boolean. |
| R6 | Sistem menyediakan kemampuan mengubah status penyelesaian tugas atau kegiatan. | `set_status()` dan `parse_status()` pada `antingaret.py` | Terpenuhi | Status setiap catatan dapat diubah menjadi `selesai` maupun `belum`. |
| R7 | Sistem menyediakan kemampuan menampilkan daftar berdasarkan status penyelesaian. | `filter_status()` dan `format_rows()` pada `antingaret.py` | Terpenuhi | Pengguna dapat menyaring catatan menggunakan perintah `saring selesai` atau `saring belum`. |
| R8 | Sistem menyediakan kemampuan menetapkan tanggal tenggat pada setiap tugas dan kegiatan. | `set_date()` pada `antingaret.py` | Terpenuhi | Pengguna dapat menetapkan tanggal menggunakan format YYYY-MM-DD. |
| R9 | Sistem menampilkan informasi tenggat tugas dan jadwal pelaksanaan kegiatan. | `list_items()`, `format_item()`, dan `set_date()` pada `antingaret.py` | Terpenuhi | Tanggal tugas ditampilkan dengan label `tenggat`, sedangkan tanggal kegiatan ditampilkan dengan label `jadwal`. |
| R10 | Sistem menyediakan daftar tugas dan kegiatan berdasarkan urutan waktu. | `sort_by_date()` pada `antingaret.py` | Terpenuhi | Catatan diurutkan berdasarkan tanggal secara menaik. Catatan tanpa tanggal ditempatkan di bagian akhir. |
| R11 | Sistem mengidentifikasi tugas yang telah melewati tenggat dan masih belum selesai. | `find_overdue()` dan `run_command()` pada `antingaret.py` | Terpenuhi | Sistem menampilkan tugas yang tanggalnya telah berlalu dan statusnya masih belum selesai. |

### Hasil Evaluasi

Berdasarkan pemeriksaan terhadap 11 requirement, seluruh kebutuhan telah memiliki implementasi pada source code aplikasi Anti-Ngaret.

Tidak ditemukan requirement yang belum memiliki fungsi pendukung. Implementasi juga telah menyediakan validasi untuk beberapa masukan yang tidak sesuai, seperti jenis catatan, status, nomor catatan, dan format tanggal.

Namun, pemenuhan requirement secara implementasi perlu dibedakan dari keberhasilan pengujian. Kepastian bahwa seluruh fungsi berjalan sesuai harapan ditentukan melalui eksekusi test case pada bagian berikutnya.

---

# 2. Tabel Test Case

Pengujian dilakukan menggunakan metode *Black Box Testing*, yaitu dengan memberikan masukan melalui CLI dan mengamati keluaran yang dihasilkan oleh aplikasi.

Setiap test case disusun berdasarkan requirement R1 sampai R11. Pengujian tambahan juga dilakukan terhadap masukan yang tidak valid dan kondisi khusus (*edge case*) untuk memeriksa ketahanan fungsi program.

Kolom Expected Result merupakan hasil yang diharapkan berdasarkan requirement sebelum pengujian dilakukan. Sementara itu, kolom Actual Result diisi berdasarkan keluaran aktual setelah program dijalankan.

**Keterangan:** Tanda titik koma (;) pada kolom Input memisahkan perintah yang diketik pada baris CLI yang berbeda. Khusus pengujian penyimpanan data, proses dilanjutkan pada sesi aplikasi berikutnya.

### Tabel Test Case

| ID | Req. | Input | Expected result | Actual result | Result |
|---|---|---|---|---|---|
| T1 | R1 | `tambah tugas Kerjakan laporan` ; `keluar` | Sistem berhasil menambahkan tugas baru dan memberikan konfirmasi kepada pengguna. | `Tugas 'Kerjakan laporan' ditambahkan sebagai nomor 1.` | pass |
| T2 | R1 | `tambah acara Acara tidak valid` ; `keluar` | Sistem menolak jenis catatan yang tidak sesuai dengan pilihan tugas atau kegiatan dan memberikan pesan kesalahan. | `Jenis harus 'tugas' atau 'kegiatan' dan judul wajib diisi.` | pass |
| T3 | R1 | `tambah tugas` ; `keluar` | Sistem menolak penambahan catatan yang tidak memiliki judul. | `Jenis harus 'tugas' atau 'kegiatan' dan judul wajib diisi.` | pass |
| T4 | R2 | Sesi 1: `tambah kegiatan Rapat organisasi` ; `keluar`. Sesi 2: `daftar` ; `keluar` | Judul kegiatan tersimpan dan tetap dapat ditampilkan setelah aplikasi ditutup dan dijalankan kembali. | `1. [ ] (kegiatan) Rapat organisasi  jadwal : -` | pass |
| T5 | R3 | `tambah tugas Laporan praktikum` ; `tambah kegiatan Rapat himpunan` ; `daftar` ; `keluar` | Sistem menampilkan seluruh tugas dan kegiatan yang telah ditambahkan dalam satu daftar. | `1. [ ] (tugas)    Laporan praktikum tenggat: -`<br>`2. [ ] (kegiatan) Rapat himpunan    jadwal : -` | pass |
| T6 | R4 | `tambah tugas Draf awal` ; `ubah 1 Revisi draf akhir` ; `daftar` ; `keluar` | Judul catatan berhasil diubah dan daftar menampilkan judul terbaru. | `Catatan nomor 1 diubah menjadi 'Revisi draf akhir'.`<br>`1. [ ] (tugas)    Revisi draf akhir tenggat: -` | pass |
| T7 | R4 | `tambah kegiatan Rapat divisi` ; `hapus 1` ; `daftar` ; `keluar` | Catatan berhasil dihapus dan tidak lagi muncul dalam daftar. | `Catatan 'Rapat divisi' dihapus.`<br>`Tidak ada catatan.` | pass |
| T8 | R4 | `tambah tugas Tugas awal` ; `ubah abc Judul baru` ; `keluar` | Sistem menolak nomor catatan yang bukan angka dan memberikan pesan kesalahan. | `Catatan nomor abc tidak ditemukan.` | pass |
| T9 | R5 | `tambah tugas Membaca materi` ; `tambah kegiatan Menghadiri rapat` ; `status 1 selesai` ; `status 2 selesai` ; `daftar` ; `status 1 belum` ; `status 2 belum` ; `daftar` ; `keluar` | Sistem menerima kedua status untuk tugas maupun kegiatan dan menampilkan indikator penyelesaian yang sesuai. | `1. [✓] (tugas)    Membaca materi    tenggat: -`<br>`2. [✓] (kegiatan) Menghadiri rapat  jadwal : -`<br>`1. [ ] (tugas)    Membaca materi    tenggat: -`<br>`2. [ ] (kegiatan) Menghadiri rapat  jadwal : -` | pass |
| T10 | R5 | `tambah tugas Tugas awal` ; `status 1 proses` ; `keluar` | Sistem menolak status yang tidak termasuk pilihan selesai atau belum. | `Status harus 'selesai' atau 'belum'.` | pass |
| T11 | R6 | `tambah tugas Menyusun makalah` ; `status 1 selesai` ; `daftar` ; `keluar` | Sistem berhasil mengubah status tugas menjadi selesai dan menampilkan perubahan tersebut. | `Status catatan nomor 1 diubah menjadi selesai.`<br>`1. [✓] (tugas)    Menyusun makalah  tenggat: -` | pass |
| T12 | R7 | `tambah tugas Tugas selesai` ; `tambah kegiatan Kegiatan aktif` ; `status 1 selesai` ; `saring selesai` ; `saring belum` ; `keluar` | Perintah penyaringan selesai hanya menampilkan catatan selesai, sedangkan penyaringan belum hanya menampilkan catatan belum selesai. | `1. [✓] (tugas)    Tugas selesai     tenggat: -`<br>`2. [ ] (kegiatan) Kegiatan aktif    jadwal : -` | pass |
| T13 | R8 | `tambah tugas Pengumpulan esai` ; `tenggat 1 2026-12-20` ; `daftar` ; `keluar` | Sistem berhasil menetapkan tanggal tenggat dan menyimpannya pada catatan tugas. | `Tanggal catatan nomor 1 ditetapkan ke 2026-12-20.`<br>`1. [ ] (tugas)    Pengumpulan esai  tenggat: 2026-12-20` | pass |
| T14 | R8 | `tambah tugas Tugas tanggal` ; `tenggat 1 2026-1-5` ; `keluar` | Sistem menolak format tanggal yang tidak sesuai dengan format YYYY-MM-DD. | `Format tanggal salah. Gunakan YYYY-MM-DD.` | pass |
| T15 | R8 | `tambah tugas Tugas tanggal` ; `tenggat 9 2026-12-20` ; `keluar` | Sistem menolak penetapan tanggal pada nomor catatan yang tidak tersedia. | `Catatan nomor 9 tidak ditemukan.` | pass |
| T16 | R9 | `tambah tugas Ujian akhir` ; `tambah kegiatan Seminar kampus` ; `tenggat 1 2026-12-22` ; `tenggat 2 2026-12-18` ; `daftar` ; `keluar` | Sistem menampilkan tanggal tugas sebagai tenggat dan tanggal kegiatan sebagai jadwal pelaksanaan. | `1. [ ] (tugas)    Ujian akhir       tenggat: 2026-12-22`<br>`2. [ ] (kegiatan) Seminar kampus    jadwal : 2026-12-18` | pass |
| T17 | R10 | `tambah tugas Deadline kedua` ; `tambah kegiatan Jadwal pertama` ; `tambah tugas Tanpa tanggal` ; `tenggat 1 2026-12-20` ; `tenggat 2 2026-12-10` ; `urut` ; `keluar` | Sistem menampilkan catatan berdasarkan tanggal secara berurutan dari tanggal paling awal hingga paling akhir. Catatan tanpa tanggal ditempatkan di akhir. | `2. [ ] (kegiatan) Jadwal pertama    jadwal : 2026-12-10`<br>`1. [ ] (tugas)    Deadline kedua    tenggat: 2026-12-20`<br>`3. [ ] (tugas)    Tanpa tanggal     tenggat: -`<br>`Catatan tanpa tanggal ditaruh di akhir daftar.` | pass |
| T18 | R11 | `tambah tugas Tugas lewat tenggat` ; `tambah tugas Tugas selesai` ; `tambah kegiatan Kegiatan lampau` ; `tambah tugas Tugas mendatang` ; `tenggat 1 2000-01-01` ; `tenggat 2 2000-01-02` ; `tenggat 3 2000-01-03` ; `tenggat 4 2999-01-01` ; `status 2 selesai` ; `terlambat` ; `keluar` | Sistem hanya menampilkan tugas yang tanggalnya telah lewat dan masih belum selesai. Tugas selesai, kegiatan, dan tugas mendatang tidak ditampilkan. | `1. [ ] (tugas)    Tugas lewat tenggat tenggat: 2000-01-01` | pass |
| T19 | R11 | `tambah tugas Tenggat hari ini` ; `tenggat 1 2026-12-16` ; `terlambat` ; `keluar` | Tugas yang memiliki tenggat tepat pada tanggal pengujian tidak boleh diidentifikasi sebagai tugas yang telah melewati tenggat. | `Tidak ada tugas terlambat.` | pass |

### Ringkasan Pengelompokan Test Case

| Requirement | Jumlah Test Case | ID Test |
|---|---:|---|
| R1 | 3 | T1–T3 |
| R2 | 1 | T4 |
| R3 | 1 | T5 |
| R4 | 3 | T6–T8 |
| R5 | 2 | T9–T10 |
| R6 | 1 | T11 |
| R7 | 1 | T12 |
| R8 | 3 | T13–T15 |
| R9 | 1 | T16 |
| R10 | 1 | T17 |
| R11 | 2 | T18–T19 |
| **Total** | **19** | **T1–T19** |

---

# 3. Eksekusi Test dan Hasil Aktual

Eksekusi pengujian bertujuan untuk mengetahui apakah program menghasilkan keluaran yang sesuai dengan hasil yang diharapkan pada setiap test case.

Pengujian dilakukan dengan menjalankan aplikasi Anti-Ngaret melalui terminal menggunakan perintah:

`python src/antingaret.py`

### 3.1 Lingkungan Pengujian

| Komponen | Keterangan |
|---|---|
| Nama aplikasi | Anti-Ngaret |
| Bahasa pemrograman | Python |
| Antarmuka | Command Line Interface (CLI) |
| Metode pengujian | Black Box Testing |
| Penyimpanan data | JSON (`antingaret.json`) |
| Tanggal pengujian | 2026-12-16 |
| Versi Python | 3.14.10 |
| Cara eksekusi | Perintah dikirim ke CLI melalui skrip, dengan berkas data kosong untuk setiap test case |
| Perintah eksekusi | `python src/antingaret.py` |
| Source code | `antingaret.py` |

### 3.2 Prosedur Eksekusi

Pengujian dilakukan melalui beberapa tahapan berikut:

1. Menyiapkan source code aplikasi Anti-Ngaret.
2. Menjalankan program melalui terminal menggunakan perintah `python src/antingaret.py`.
3. Memberikan masukan sesuai skenario pada setiap test case.
4. Mengamati keluaran program dan membandingkannya dengan expected result.
5. Memeriksa penyimpanan data menggunakan pengujian lintas sesi pada T4.
6. Mencatat keluaran aktual, termasuk pesan kesalahan yang muncul ketika program menerima masukan tidak valid.
7. Menentukan hasil pengujian berdasarkan kesesuaian actual result dengan expected result.

Setiap test case sebaiknya dijalankan menggunakan data pengujian yang terpisah agar tidak dipengaruhi oleh hasil pengujian sebelumnya. Khusus T4, proses pengujian harus menggunakan berkas penyimpanan yang sama pada dua sesi aplikasi.

### 3.3 Daftar Perintah untuk Eksekusi oleh Tim

Berikut daftar perintah yang dapat digunakan untuk menjalankan pengujian secara mandiri.

**Pengujian R1–R3:**

```bash
# T1
tambah tugas Kerjakan laporan

# T2
tambah acara Acara tidak valid

# T3
tambah tugas

# T4 - sesi pertama
tambah kegiatan Rapat organisasi
keluar

# T4 - sesi kedua
daftar

# T5
tambah tugas Laporan praktikum
tambah kegiatan Rapat himpunan
daftar
```

**Pengujian R4–R7:**

```bash
# T6
tambah tugas Draf awal
ubah 1 Revisi draf akhir
daftar

# T7
tambah kegiatan Rapat divisi
hapus 1
daftar

# T8
tambah tugas Tugas awal
ubah abc Judul baru

# T9
tambah tugas Membaca materi
tambah kegiatan Menghadiri rapat
status 1 selesai
status 2 selesai
daftar
status 1 belum
status 2 belum
daftar

# T10
tambah tugas Tugas awal
status 1 proses

# T11
tambah tugas Menyusun makalah
status 1 selesai
daftar

# T12
tambah tugas Tugas selesai
tambah kegiatan Kegiatan aktif
status 1 selesai
saring selesai
saring belum
```

**Pengujian R8–R11:**

```bash
# T13
tambah tugas Pengumpulan esai
tenggat 1 2026-12-20
daftar

# T14
tambah tugas Tugas tanggal
tenggat 1 2026-1-5

# T15
tambah tugas Tugas tanggal
tenggat 9 2026-12-20

# T16
tambah tugas Ujian akhir
tambah kegiatan Seminar kampus
tenggat 1 2026-12-22
tenggat 2 2026-12-18
daftar

# T17
tambah tugas Deadline kedua
tambah kegiatan Jadwal pertama
tambah tugas Tanpa tanggal
tenggat 1 2026-12-20
tenggat 2 2026-12-10
urut

# T18
tambah tugas Tugas lewat tenggat
tambah tugas Tugas selesai
tambah kegiatan Kegiatan lampau
tambah tugas Tugas mendatang
tenggat 1 2000-01-01
tenggat 2 2000-01-02
tenggat 3 2000-01-03
tenggat 4 2999-01-01
status 2 selesai
terlambat

# T19
tambah tugas Tenggat hari ini
tenggat 1 2026-12-16
terlambat
```

### 3.4 Penentuan Hasil Pengujian

Setelah seluruh test case dijalankan, hasil aktual dicatat ke dalam tabel pada bagian 2. Kolom Actual Result memuat keluaran dari perintah yang diuji; keluaran perintah persiapan tidak ditulis.

Ketentuan pengisian hasil:

- **pass:** Apabila actual result sesuai dengan expected result.
- **fail:** Apabila actual result tidak sesuai dengan expected result.
- **[BELUM DIUJI]:** Apabila test case belum dieksekusi.

Pesan kesalahan yang muncul harus dicatat sesuai keluaran aktual program dan tidak boleh diganti dengan pesan yang diperkirakan.

---

# 4. Perbaikan Bug dan Pengujian Ulang

Bagian ini bertujuan untuk mengidentifikasi kesalahan implementasi berdasarkan hasil test case yang gagal. Apabila ditemukan test case yang tidak sesuai dengan expected result, penyebab kesalahan dianalisis, kemudian diberikan usulan perbaikan kode.

### 4.1 Identifikasi Bug

Identifikasi bug dilakukan berdasarkan hasil pengujian pada bagian sebelumnya.

Suatu kondisi dinyatakan sebagai bug apabila keluaran aktual program tidak sesuai dengan hasil yang diharapkan berdasarkan requirement.

Apabila ditemukan kegagalan, tim perlu melakukan langkah berikut:

1. Mengidentifikasi ID test case yang menghasilkan status fail.
2. Menelusuri fungsi pada source code yang menyebabkan kegagalan.
3. Menjelaskan penyebab terjadinya bug.
4. Menyusun perbaikan kode tanpa menambahkan fitur baru di luar requirement.
5. Menjalankan kembali test case yang sebelumnya gagal.
6. Mencatat hasil setelah perbaikan.

### 4.2 Tabel Perbaikan Bug

| ID Test | Penyebab Bug | Perbaikan | Hasil Setelah Perbaikan |
|---|---|---|---|
| - | Tidak ada test case yang gagal. | Tidak ada perubahan kode. | - |

### 4.3 Kesimpulan Perbaikan

Dari 19 test case yang dijalankan, 19 berstatus pass dan 0 berstatus fail. Keluaran aktual pada seluruh test case sesuai dengan expected result, sehingga source code tidak diubah pada tahap ini.

Hasil ini hanya berlaku untuk kondisi yang tercakup pada T1–T19.
