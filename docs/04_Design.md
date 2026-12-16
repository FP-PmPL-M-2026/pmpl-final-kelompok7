# 04. DESIGN — Proyek Akhir Pengembangan Perangkat Lunak

**Nama aplikasi:** AntiNgaret  
**Penanggung jawab:** Kun Maliki Z.D.

Dokumen ini menjadi acuan tahap Code. Rancangan diturunkan dari dokumen `02_Requirements.md` (R1–R11) dan `03_use_case/use_cases.md` (UC1–UC9). Jika rancangan berubah saat implementasi, dokumen ini harus diperbarui juga.

## 1. Keputusan Desain

Catatan akhir `03_use_case/use_cases.md` menyebutkan perbedaan pengertian informasi waktu antara R8 dan R9. Keputusan desainnya adalah sebagai berikut.

- Setiap catatan memiliki satu kolom waktu bernama `tanggal` dengan format `YYYY-MM-DD`.
- Untuk catatan berjenis `tugas`, `tanggal` berarti **tenggat penyelesaian**.
- Untuk catatan berjenis `kegiatan`, `tanggal` berarti **jadwal pelaksanaan**.
- Kolom `tanggal` boleh kosong (`null`) karena tanggal ditetapkan terpisah melalui perintah `tenggat` (UC7).
- Identifikasi keterlambatan (R11, UC9) hanya berlaku untuk catatan berjenis `tugas`.

Dengan satu kolom waktu, penyimpanan (R8), penampilan (R9), dan pengurutan (R10) cukup memakai satu aturan yang sama untuk kedua jenis catatan.

## 2. Perintah (Commands)

Aplikasi berjalan sebagai *prompt* interaktif `antingaret>`. Pengguna mengetik satu perintah per baris. Nomor catatan adalah nomor urut yang tampil pada perintah `daftar`.

| Perintah | Fungsi | Contoh | UC |
|---|---|---|---|
| `tambah <jenis> <judul>` | Menambahkan tugas atau kegiatan baru | `tambah tugas Laporan PMPL` | UC1 |
| `daftar` | Menampilkan seluruh catatan beserta tanggalnya | `daftar` | UC2 |
| `ubah <nomor> <judul baru>` | Mengubah judul catatan | `ubah 1 Laporan Akhir PMPL` | UC3 |
| `hapus <nomor>` | Menghapus catatan | `hapus 2` | UC4 |
| `status <nomor> <selesai\|belum>` | Mengubah status penyelesaian | `status 1 selesai` | UC5 |
| `saring <selesai\|belum>` | Menampilkan catatan berdasarkan status | `saring belum` | UC6 |
| `tenggat <nomor> <YYYY-MM-DD>` | Menetapkan tanggal pada catatan | `tenggat 1 2026-12-20` | UC7 |
| `urut` | Menampilkan catatan terurut dari tanggal paling awal | `urut` | UC8 |
| `terlambat` | Menampilkan tugas yang lewat tenggat dan belum selesai | `terlambat` | UC9 |
| `bantuan` | Menampilkan daftar perintah | `bantuan` | – |
| `keluar` | Menyimpan data dan menutup aplikasi | `keluar` | – |

Nilai `<jenis>` hanya boleh `tugas` atau `kegiatan`.

## 3. Penyimpanan Data (Data Storage)

Catatan disimpan dalam berkas `antingaret.json` di direktori aplikasi. Berkas dibaca saat aplikasi dimulai. Berkas ditulis ulang setiap kali data berubah, sehingga data tetap aman walaupun aplikasi ditutup tanpa `keluar`.

```json
[
  {"jenis": "tugas", "judul": "Laporan PMPL", "tanggal": "2026-12-20", "selesai": false},
  {"jenis": "kegiatan", "judul": "Rapat HMTC", "tanggal": "2026-12-18", "selesai": false},
  {"jenis": "tugas", "judul": "Kuis Basis Data", "tanggal": null, "selesai": true}
]
```

| Kolom | Tipe | Keterangan | Requirement |
|---|---|---|---|
| `jenis` | string | `"tugas"` atau `"kegiatan"` | R1 |
| `judul` | string | Nama atau judul catatan, tidak boleh kosong | R2 |
| `tanggal` | string / null | Tenggat (tugas) atau jadwal (kegiatan), format `YYYY-MM-DD` | R8, R9 |
| `selesai` | boolean | `false` = belum selesai, `true` = selesai | R5 |

Catatan baru selalu dibuat dengan `"tanggal": null` dan `"selesai": false`.

## 4. Contoh Tampilan

Perintah `daftar`, `saring`, `urut`, dan `terlambat` memakai format baris yang sama:

```
antingaret> daftar
 1. [ ] (tugas)    Laporan PMPL      tenggat: 2026-12-20
 2. [ ] (kegiatan) Rapat HMTC        jadwal : 2026-12-18
 3. [✓] (tugas)    Kuis Basis Data   tenggat: -
```

`[ ]` berarti belum selesai dan `[✓]` berarti selesai. Label waktu `tenggat` atau `jadwal` mengikuti jenis catatan (R9).

## 5. Penanganan Kesalahan

Pesan berikut mewujudkan alur alternatif pada setiap Use Case. Aplikasi tidak berhenti saat terjadi kesalahan masukan; pengguna dapat langsung mengetik perintah berikutnya.

| Kondisi | Pesan | UC |
|---|---|---|
| Perintah tidak dikenal | `Perintah tidak dikenal. Ketik 'bantuan'.` | semua |
| Jenis bukan `tugas`/`kegiatan` atau judul kosong | `Jenis harus 'tugas' atau 'kegiatan' dan judul wajib diisi.` | UC1, UC3 |
| Nomor bukan angka atau di luar daftar | `Catatan nomor <n> tidak ditemukan.` | UC3, UC4, UC5, UC7 |
| Status bukan `selesai`/`belum` | `Status harus 'selesai' atau 'belum'.` | UC5, UC6 |
| Tanggal tidak sesuai `YYYY-MM-DD` | `Format tanggal salah. Gunakan YYYY-MM-DD.` | UC7 |
| Daftar kosong / tidak ada yang cocok | `Tidak ada catatan.` | UC2, UC6 |
| Ada catatan tanpa tanggal saat `urut` | `Catatan tanpa tanggal ditaruh di akhir daftar.` | UC8 |
| Tidak ada tugas terlambat | `Tidak ada tugas terlambat.` | UC9 |
| `antingaret.json` gagal dibaca atau ditulis | `Gagal membaca/menyimpan data: <alasan>` | UC1–UC9 |

## 6. Struktur Kode (Code Structure)

Seluruh kode berada dalam satu berkas `antingaret.py` dan hanya memakai pustaka standar Python (`json`, `datetime`).

| Fungsi | Tugas | Req | UC |
|---|---|---|---|
| `load_data()` | Membaca `antingaret.json`; mengembalikan list kosong jika berkas belum ada | R3 | UC2 |
| `save_data(data)` | Menulis seluruh catatan ke `antingaret.json` | R1, R4, R6, R8 | UC1, UC3–UC5, UC7 |
| `get_index(data, nomor)` | Mengubah nomor tampilan menjadi indeks list dan memvalidasinya | R4, R6, R8 | UC3–UC5, UC7 |
| `format_item(nomor, item)` | Menyusun satu baris tampilan dengan label `tenggat`/`jadwal` | R9 | UC2, UC6, UC8, UC9 |
| `add_item(data, jenis, judul)` | Menambahkan catatan baru | R1, R2 | UC1 |
| `list_items(data)` | Menampilkan seluruh catatan dalam satu daftar | R3, R9 | UC2 |
| `edit_item(data, nomor, judul)` | Mengubah judul catatan | R4 | UC3 |
| `delete_item(data, nomor)` | Menghapus catatan | R4 | UC4 |
| `set_status(data, nomor, status)` | Mengubah status menjadi selesai atau belum | R5, R6 | UC5 |
| `filter_status(data, status)` | Menampilkan catatan dengan status tertentu | R7 | UC6 |
| `set_date(data, nomor, tanggal)` | Memvalidasi format tanggal lalu menyimpannya | R8 | UC7 |
| `sort_by_date(data)` | Menampilkan catatan terurut berdasarkan `tanggal`, yang kosong di akhir | R10 | UC8 |
| `find_overdue(data, today)` | Mengembalikan tugas dengan `tanggal < today` dan `selesai == false` | R11 | UC9 |
| `main()` | Menjalankan *prompt*, membaca perintah, dan memanggil fungsi yang sesuai | – | semua |

Fungsi `filter_status`, `sort_by_date`, dan `find_overdue` hanya membaca data dan tidak mengubah urutan atau isi `antingaret.json`. Hal ini sesuai pascakondisi UC6, UC8, dan UC9. Nomor yang ditampilkan oleh ketiga fungsi tersebut tetap nomor asli dari `daftar`, sehingga pengguna dapat langsung memakainya pada perintah lain.

Fungsi `find_overdue` menerima parameter `today` agar dapat diuji dengan tanggal tetap pada tahap Testing.

## 7. Matriks Keterlacakan Desain

| Requirement | Use Case | Perintah | Fungsi |
|---|---|---|---|
| R1 | UC1 | `tambah` | `add_item()`, `save_data()` |
| R2 | UC1 | `tambah` | `add_item()` |
| R3 | UC2 | `daftar` | `list_items()`, `load_data()` |
| R4 | UC3, UC4 | `ubah`, `hapus` | `edit_item()`, `delete_item()` |
| R5 | UC5 | `status` | `set_status()` |
| R6 | UC5 | `status` | `set_status()` |
| R7 | UC6 | `saring` | `filter_status()` |
| R8 | UC7 | `tenggat` | `set_date()` |
| R9 | UC2 | `daftar` | `format_item()` |
| R10 | UC8 | `urut` | `sort_by_date()` |
| R11 | UC9 | `terlambat` | `find_overdue()` |
