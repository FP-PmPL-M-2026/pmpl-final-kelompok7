import unittest
from datetime import date

import antingaret as app


def sample():
    return [
        {"jenis": "tugas", "judul": "Laporan PMPL", "tanggal": "2026-12-20", "selesai": False},
        {"jenis": "kegiatan", "judul": "Rapat HMTC", "tanggal": "2026-12-18", "selesai": False},
        {"jenis": "tugas", "judul": "Kuis Basis Data", "tanggal": None, "selesai": True},
    ]


class TestAntiNgaret(unittest.TestCase):
    def test_tambah(self):
        data = []
        app.add_item(data, "tugas", "Laporan")
        self.assertEqual(data, [{"jenis": "tugas", "judul": "Laporan", "tanggal": None, "selesai": False}])
        with self.assertRaises(app.AppError):
            app.add_item(data, "rapat", "X")
        with self.assertRaises(app.AppError):
            app.add_item(data, "tugas", "  ")

    def test_format_daftar(self):
        self.assertEqual(app.list_items(sample()).splitlines(), [
            " 1. [ ] (tugas)    Laporan PMPL      tenggat: 2026-12-20",
            " 2. [ ] (kegiatan) Rapat HMTC        jadwal : 2026-12-18",
            " 3. [✓] (tugas)    Kuis Basis Data   tenggat: -",
        ])
        self.assertEqual(app.list_items([]), "Tidak ada catatan.")

    def test_nomor_tidak_valid(self):
        for n in ("0", "4", "abc"):
            with self.assertRaises(app.AppError):
                app.delete_item(sample(), n)

    def test_status_dan_saring(self):
        data = sample()
        app.set_status(data, "1", "selesai")
        self.assertTrue(data[0]["selesai"])
        self.assertIn(" 2.", app.filter_status(data, "belum"))
        self.assertNotIn(" 1.", app.filter_status(data, "belum"))
        with self.assertRaises(app.AppError):
            app.set_status(data, "1", "done")

    def test_tenggat(self):
        data = sample()
        app.set_date(data, "3", "2026-12-01")
        self.assertEqual(data[2]["tanggal"], "2026-12-01")
        for bad in ("2026-13-01", "2026-1-5", "20261205", ""):
            with self.assertRaises(app.AppError):
                app.set_date(data, "3", bad)

    def test_urut(self):
        lines = app.sort_by_date(sample()).splitlines()
        self.assertTrue(lines[0].startswith(" 2."))
        self.assertTrue(lines[2].startswith(" 3."))
        self.assertEqual(lines[3], "Catatan tanpa tanggal ditaruh di akhir daftar.")

    def test_terlambat(self):
        rows = app.find_overdue(sample(), date(2026, 12, 21))
        self.assertEqual([n for n, _ in rows], [1])  # kegiatan dan tugas selesai tidak dihitung
        self.assertEqual(app.find_overdue(sample(), date(2026, 12, 20)), [])

    def test_perintah_tidak_dikenal(self):
        with self.assertRaises(app.AppError):
            app.run_command([], "lompat")


if __name__ == "__main__":
    unittest.main()
