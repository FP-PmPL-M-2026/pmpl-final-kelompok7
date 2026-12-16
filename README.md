# pmpl-final-kelompok7

# AntiNgaret

Aplikasi CLI berbasis Python untuk mencatat tugas dan kegiatan mahasiswa.

**Kelompok 7**

- Kun Maliki Zurama Danusugondo
- Raffa Satria Sujarwanto

## Prasyarat

- Python 3 (tanpa pustaka tambahan)
- Git

## Cara Menjalankan

1. Clone repository:

    ```bash
    git clone https://github.com/FP-PmPL-M-2026/pmpl-final-kelompok7.git
    ```

2. Masuk ke folder proyek:

    ```bash
    cd pmpl-final-kelompok7
    ```

3. Jalankan aplikasi:

    ```bash
    python src/antingaret.py
    ```

    Jika `python` tidak dikenali, gunakan `python3` (Linux/macOS) atau `py` (Windows).

## Daftar Perintah

Ketik perintah setelah prompt `antingaret>`.

| Perintah                          | Fungsi                                                 |
| --------------------------------- | ------------------------------------------------------ |
| `tambah <jenis> <judul>`          | Menambahkan catatan; jenis: `tugas` atau `kegiatan`    |
| `daftar`                          | Menampilkan seluruh catatan                            |
| `ubah <nomor> <judul baru>`       | Mengubah judul catatan                                 |
| `hapus <nomor>`                   | Menghapus catatan                                      |
| `status <nomor> <selesai\|belum>` | Mengubah status penyelesaian                           |
| `saring <selesai\|belum>`         | Menampilkan catatan berdasarkan status                 |
| `tenggat <nomor> <YYYY-MM-DD>`    | Menetapkan tenggat tugas atau jadwal kegiatan          |
| `urut`                            | Mengurutkan tampilan dari tanggal paling awal          |
| `terlambat`                       | Menampilkan tugas yang lewat tenggat dan belum selesai |
| `bantuan`                         | Menampilkan daftar perintah                            |
| `keluar`                          | Menyimpan data dan menutup aplikasi                    |

## Contoh Penggunaan

```
antingaret> tambah tugas Laporan PMPL
Tugas 'Laporan PMPL' ditambahkan sebagai nomor 1.
antingaret> tenggat 1 2026-12-20
Tanggal catatan nomor 1 ditetapkan ke 2026-12-20.
antingaret> daftar
 1. [ ] (tugas)    Laporan PMPL      tenggat: 2026-12-20
```

## Penyimpanan Data

Catatan tersimpan otomatis di `src/antingaret.json` setiap kali data berubah.
