"""AntiNgaret — aplikasi CLI pengelola tugas dan kegiatan mahasiswa.

Implementasi mengikuti dokumen FP PMPL/04_Design.md.
"""

import json
import sys
from datetime import date, datetime
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "antingaret.json"

JENIS = ("tugas", "kegiatan")
STATUS = {"selesai": True, "belum": False}

MSG_JENIS = "Jenis harus 'tugas' atau 'kegiatan' dan judul wajib diisi."
MSG_STATUS = "Status harus 'selesai' atau 'belum'."
MSG_TANGGAL = "Format tanggal salah. Gunakan YYYY-MM-DD."
MSG_KOSONG = "Tidak ada catatan."

BANTUAN = """Perintah:
  tambah <jenis> <judul>          Menambahkan tugas atau kegiatan baru
  daftar                          Menampilkan seluruh catatan
  ubah <nomor> <judul baru>       Mengubah judul catatan
  hapus <nomor>                   Menghapus catatan
  status <nomor> <selesai|belum>  Mengubah status penyelesaian
  saring <selesai|belum>          Menampilkan catatan berdasarkan status
  tenggat <nomor> <YYYY-MM-DD>    Menetapkan tanggal pada catatan
  urut                            Menampilkan catatan terurut berdasarkan tanggal
  terlambat                       Menampilkan tugas yang lewat tenggat
  bantuan                         Menampilkan daftar perintah
  keluar                          Menyimpan data dan menutup aplikasi
<jenis> hanya boleh 'tugas' atau 'kegiatan'."""


class AppError(Exception):
    """Kesalahan masukan pengguna; pesannya ditampilkan apa adanya."""


# ---------- Penyimpanan ----------

def load_data():
    """Membaca antingaret.json; list kosong jika berkas belum ada."""
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    """Menulis seluruh catatan ke antingaret.json."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ---------- Bantu ----------

def get_index(data, nomor):
    """Mengubah nomor tampilan (mulai 1) menjadi indeks list."""
    try:
        idx = int(nomor) - 1
    except (TypeError, ValueError):
        raise AppError(f"Catatan nomor {nomor} tidak ditemukan.")
    if not 0 <= idx < len(data):
        raise AppError(f"Catatan nomor {nomor} tidak ditemukan.")
    return idx


def format_item(nomor, item):
    """Satu baris tampilan; label 'tenggat' untuk tugas, 'jadwal' untuk kegiatan."""
    centang = "✓" if item["selesai"] else " "
    label = "tenggat" if item["jenis"] == "tugas" else "jadwal "
    jenis = f"({item['jenis']})".ljust(10)
    return f"{nomor:>2}. [{centang}] {jenis} {item['judul']:<17} {label}: {item['tanggal'] or '-'}"


def format_rows(rows):
    """rows: list (nomor, item). Mengembalikan teks daftar atau pesan kosong."""
    if not rows:
        return MSG_KOSONG
    return "\n".join(format_item(n, it) for n, it in rows)


def numbered(data):
    return list(enumerate(data, start=1))


def parse_status(status):
    if status not in STATUS:
        raise AppError(MSG_STATUS)
    return STATUS[status]


# ---------- Fungsi utama (UC1–UC9) ----------

def add_item(data, jenis, judul):
    """UC1 — R1, R2."""
    judul = (judul or "").strip()
    if jenis not in JENIS or not judul:
        raise AppError(MSG_JENIS)
    data.append({"jenis": jenis, "judul": judul, "tanggal": None, "selesai": False})
    return f"{jenis.capitalize()} '{judul}' ditambahkan sebagai nomor {len(data)}."


def list_items(data):
    """UC2 — R3, R9."""
    return format_rows(numbered(data))


def edit_item(data, nomor, judul):
    """UC3 — R4."""
    idx = get_index(data, nomor)
    judul = (judul or "").strip()
    if not judul:
        raise AppError(MSG_JENIS)
    data[idx]["judul"] = judul
    return f"Catatan nomor {nomor} diubah menjadi '{judul}'."


def delete_item(data, nomor):
    """UC4 — R4."""
    item = data.pop(get_index(data, nomor))
    return f"Catatan '{item['judul']}' dihapus."


def set_status(data, nomor, status):
    """UC5 — R5, R6."""
    idx = get_index(data, nomor)
    data[idx]["selesai"] = parse_status(status)
    return f"Status catatan nomor {nomor} diubah menjadi {status}."


def filter_status(data, status):
    """UC6 — R7. Hanya membaca; nomor tetap nomor asli."""
    selesai = parse_status(status)
    return format_rows([(n, it) for n, it in numbered(data) if it["selesai"] == selesai])


def set_date(data, nomor, tanggal):
    """UC7 — R8."""
    idx = get_index(data, nomor)
    try:
        valid = datetime.strptime(tanggal, "%Y-%m-%d").strftime("%Y-%m-%d") == tanggal
    except (TypeError, ValueError):
        valid = False
    if not valid:  # tolak juga bentuk tanpa nol di depan, mis. 2026-1-5
        raise AppError(MSG_TANGGAL)
    data[idx]["tanggal"] = tanggal
    return f"Tanggal catatan nomor {nomor} ditetapkan ke {tanggal}."


def sort_by_date(data):
    """UC8 — R10. Catatan tanpa tanggal di akhir; data asli tidak diubah."""
    rows = sorted(numbered(data), key=lambda r: (r[1]["tanggal"] is None, r[1]["tanggal"] or ""))
    text = format_rows(rows)
    if any(it["tanggal"] is None for it in data):
        text += "\nCatatan tanpa tanggal ditaruh di akhir daftar."
    return text


def find_overdue(data, today):
    """UC9 — R11. Tugas dengan tanggal < today dan belum selesai."""
    today = today.isoformat()
    return [(n, it) for n, it in numbered(data)
            if it["jenis"] == "tugas" and it["tanggal"] and it["tanggal"] < today and not it["selesai"]]


# ---------- Prompt ----------

def run_command(data, line):
    """Menjalankan satu baris perintah. Mengembalikan (teks keluaran, data berubah?)."""
    parts = line.split(maxsplit=2)
    cmd, args = parts[0].lower(), parts[1:]
    arg = lambda i: args[i] if i < len(args) else ""

    if cmd == "tambah":
        return add_item(data, arg(0), arg(1)), True
    if cmd == "daftar":
        return list_items(data), False
    if cmd == "ubah":
        return edit_item(data, arg(0), arg(1)), True
    if cmd == "hapus":
        return delete_item(data, arg(0)), True
    if cmd == "status":
        return set_status(data, arg(0), arg(1)), True
    if cmd == "saring":
        return filter_status(data, arg(0)), False
    if cmd == "tenggat":
        return set_date(data, arg(0), arg(1)), True
    if cmd == "urut":
        return sort_by_date(data), False
    if cmd == "terlambat":
        rows = find_overdue(data, date.today())
        return (format_rows(rows) if rows else "Tidak ada tugas terlambat."), False
    if cmd == "bantuan":
        return BANTUAN, False
    raise AppError("Perintah tidak dikenal. Ketik 'bantuan'.")


def main():
    try:
        data = load_data()
    except (OSError, ValueError) as e:
        # Berhenti agar berkas yang rusak tidak tertimpa list kosong.
        print(f"Gagal membaca/menyimpan data: {e}")
        sys.exit(1)

    print("AntiNgaret — ketik 'bantuan' untuk daftar perintah.")
    while True:
        try:
            line = input("antingaret> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        if line.lower() == "keluar":
            break
        try:
            output, changed = run_command(data, line)
            if changed:
                save_data(data)
            print(output)
        except AppError as e:
            print(e)
        except OSError as e:
            print(f"Gagal membaca/menyimpan data: {e}")

    try:
        save_data(data)
    except OSError as e:
        print(f"Gagal membaca/menyimpan data: {e}")
    print("Sampai jumpa!")


if __name__ == "__main__":
    main()
