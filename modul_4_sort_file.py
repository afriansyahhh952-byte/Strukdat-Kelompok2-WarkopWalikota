# WARKOP WALIKOTA — KELOMPOK 2
# Raihan: Modul 1 dan Modul 3A
# Al Zufar: Modul 2, Modul 3B dan Modul 4
# Konstruktor __init__ adalah pengecualian nama method khusus Python.

# ===== MODUL 4 — AL ZUFAR: SELECTION SORT DAN FILE I/O =====
# Pengurutan katalog memakai pertukaran data node, bukan pointer.
# Hanya boleh dilakukan saat keranjang kosong agar referensi menu tetap benar.
class AlZufarLaporan:
    def __init__(self):
        pass

    def alzufar_selection_sort_menu(self, katalog):
        p = katalog.head
        while p is not None:
            terbaik = p
            q = p.next
            while q is not None:
                if q.stok > terbaik.stok:
                    terbaik = q
                q = q.next
            if terbaik is not p:
                kode, nama, kategori, harga, stok = p.kode, p.nama, p.kategori, p.harga, p.stok
                p.kode, p.nama, p.kategori, p.harga, p.stok = terbaik.kode, terbaik.nama, terbaik.kategori, terbaik.harga, terbaik.stok
                terbaik.kode, terbaik.nama, terbaik.kategori, terbaik.harga, terbaik.stok = kode, nama, kategori, harga, stok
            p = p.next

    def alzufar_selection_sort_struk(self, riwayat):
        # Tukar seluruh isi struk agar nomor dan rincian tetap berpasangan.
        p = riwayat.head
        while p is not None:
            terbaik = p
            q = p.next
            while q is not None:
                if q.total > terbaik.total:
                    terbaik = q
                q = q.next
            if terbaik is not p:
                nomor, items, total, status = p.nomor, p.items, p.total, p.status
                p.nomor, p.items, p.total, p.status = terbaik.nomor, terbaik.items, terbaik.total, terbaik.status
                terbaik.nomor, terbaik.items, terbaik.total, terbaik.status = nomor, items, total, status
            p = p.next

    def alzufar_laporan(self, riwayat):
        self.alzufar_selection_sort_struk(riwayat)
        omzet = 0
        p = riwayat.head
        while p is not None:
            omzet += p.total
            p = p.next
        with open("laporan_warkop_walikota.txt", "w", encoding="utf-8") as f:
            f.write("LAPORAN WARKOP WALIKOTA\n")
            f.write("Jumlah transaksi: " + str(riwayat.jumlah) + "\n")
            f.write("Total omzet: Rp" + str(omzet) + "\n")
            f.write("Urutan transaksi terbesar:\n")
            p = riwayat.head
            while p is not None:
                f.write("Struk " + str(p.nomor) + " | " + p.status + " | Rp" + str(p.total) + "\n")
                item = p.items
                while item is not None:
                    f.write("  " + item.menu.nama + " x " + str(item.jumlah) + " = " + str(item.subtotal) + "\n")
                    item = item.next
                p = p.next
        print("Jumlah transaksi:", riwayat.jumlah, "Omzet: Rp", omzet)
        riwayat.alzufar_riwayat()
        print("Laporan disimpan.")

