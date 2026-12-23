# WARKOP WALIKOTA — KELOMPOK 2
# Raihan: Modul 1 dan Modul 3A
# Al Zufar: Modul 2, Modul 3B dan Modul 4
# Konstruktor __init__ adalah pengecualian nama method khusus Python.

# ===== INTEGRASI DAN ANTARMUKA CLI =====
class RaihanKasir:
    def __init__(self):
        self.katalog = RaihanMenuLinkedList()
        self.stack = RaihanUndoStack()
        self.antrean = AlZufarKitchenQueue()
        self.riwayat = AlZufarReceiptDLL()
        self.laporan = AlZufarLaporan()
        self.nomor = 1
        self.kasir_tutup = False
        self.raihan_muat_awal()

    def raihan_muat_awal(self):
        self.katalog.raihan_tambah_menu(RaihanMenuNode(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10))
        self.katalog.raihan_tambah_menu(RaihanMenuNode(102, "Es Teh Tarik", "Minuman", 12000, 8))
        self.katalog.raihan_tambah_menu(RaihanMenuNode(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5))
        self.katalog.raihan_tambah_menu(RaihanMenuNode(101, "Jalangkote (isi 3)", "Makanan", 10000, 12))
        self.katalog.raihan_tambah_menu(RaihanMenuNode(108, "Nasi Goreng", "Makanan", 15000, 8))

    def raihan_input_angka(self, pesan, minimum):
        while True:
            try:
                angka = int(input(pesan))
                if angka >= minimum:
                    return angka
            except ValueError:
                pass
            print("Masukkan bilangan bulat minimal", minimum)

    def raihan_buat_menu(self):
        kode = self.raihan_input_angka("Kode baru: ", 1)
        if self.katalog.raihan_cari(kode) is not None:
            print("Kode sudah ada.")
            return None
        nama = input("Nama: ").strip()
        if not nama:
            print("Nama tidak boleh kosong.")
            return None
        kategori = input("Kategori (1 Minuman, 2 Makanan): ").strip()
        if kategori != "1" and kategori != "2":
            print("Kategori tidak valid.")
            return None
        harga = self.raihan_input_angka("Harga: ", 1)
        stok = self.raihan_input_angka("Stok: ", 0)
        return RaihanMenuNode(kode, nama, "Minuman" if kategori == "1" else "Makanan", harga, stok)

    def raihan_pesan(self):
        kode = self.raihan_input_angka("Kode menu: ", 1)
        menu = self.katalog.raihan_cari(kode)
        if menu is None:
            print("Menu tidak ditemukan.")
            return
        jumlah = self.raihan_input_angka("Jumlah: ", 1)
        if jumlah > menu.stok:
            print("Stok tidak mencukupi.")
            return
        menu.stok -= jumlah
        self.stack.raihan_push(menu, jumlah)
        print("Item ditambahkan. Total: Rp", self.stack.total)

    def raihan_bayar(self):
        if self.stack.top is None:
            print("Tidak ada pesanan.")
            return
        # Pindahkan rantai item ke struk; stack baru untuk transaksi berikutnya.
        # Salin item dan data menu agar riwayat tidak berubah saat katalog diurutkan.
        items = None
        akhir = None
        sumber = self.stack.top
        while sumber is not None:
            m = sumber.menu
            salinan = RaihanMenuNode(m.kode, m.nama, m.kategori, m.harga, m.stok)
            item = RaihanUndoNode(salinan, sumber.jumlah)
            if items is None:
                items = item
            else:
                akhir.next = item
            akhir = item
            sumber = sumber.next
        total = self.stack.total
        self.riwayat.alzufar_tambah(self.nomor, items, total)
        p = items
        while p is not None:
            self.antrean.alzufar_enqueue(self.nomor, p.menu.nama, p.menu.kategori, p.jumlah)
            p = p.next
        print("Lunas. Nomor transaksi:", self.nomor, "Total: Rp", total)
        self.nomor += 1
        self.stack = RaihanUndoStack()

    def raihan_navigasi(self):
        p = self.riwayat.head
        if p is None:
            print("Riwayat kosong.")
            return
        while True:
            self.riwayat.alzufar_detail(p)
            pilihan = input("n berikutnya, p sebelumnya, q kembali: ").strip().lower()
            if pilihan == "q":
                return
            if pilihan == "n" and p.next is not None:
                p = p.next
            elif pilihan == "p" and p.prev is not None:
                p = p.prev
            else:
                print("Tidak tersedia atau pilihan salah.")

    def raihan_jalankan(self):
        while not self.kasir_tutup:
            print("\n========================================")
            print(" WARKOP WALIKOTA — KASIR DAN DAPUR")
            print("========================================")
            print("1. Katalog\n2. Cari menu\n3. Tambah menu\n4. Insert after")
            print("5. Buat pesanan\n6. Undo item\n7. Pembayaran")
            print("8. Antrean dapur\n9. Proses antrean\n10. Riwayat struk")
            print("11. Navigasi struk\n12. Urut stok\n13. Tutup kasir dan laporan\n0. Keluar")
            pilih = input("Pilihan: ").strip()
            if pilih == "1":
                self.katalog.raihan_tampil()
            elif pilih == "2":
                kode = self.raihan_input_angka("Kode: ", 1)
                m = self.katalog.raihan_cari(kode)
                if m is None:
                    print("Menu tidak ditemukan.")
                else:
                    print(m.kode, m.nama, m.kategori, m.harga, m.stok)
            elif pilih == "3":
                m = self.raihan_buat_menu()
                if m is not None:
                    self.katalog.raihan_tambah_menu(m)
                    print("Menu ditambahkan.")
            elif pilih == "4":
                kode = self.raihan_input_angka("Kode acuan: ", 1)
                if self.katalog.raihan_cari(kode) is None:
                    print("Kode acuan tidak ditemukan.")
                else:
                    m = self.raihan_buat_menu()
                    if m is not None:
                        self.katalog.raihan_insert_after(kode, m)
                        print("Menu disisipkan.")
            elif pilih == "5":
                self.raihan_pesan()
            elif pilih == "6":
                if self.stack.raihan_undo():
                    print("Undo berhasil. Total: Rp", self.stack.total)
                else:
                    print("Stack kosong.")
            elif pilih == "7":
                self.raihan_bayar()
            elif pilih == "8":
                self.antrean.alzufar_tampil()
            elif pilih == "9":
                n = self.antrean.alzufar_dequeue()
                if n is None:
                    print("Antrean kosong.")
                else:
                    print("Diproses:", n.nomor, n.nama, n.jumlah)
            elif pilih == "10":
                self.riwayat.alzufar_riwayat()
            elif pilih == "11":
                self.raihan_navigasi()
            elif pilih == "12":
                if self.stack.top is not None:
                    print("Selesaikan atau undo pesanan sebelum mengurutkan.")
                else:
                    self.laporan.alzufar_selection_sort_menu(self.katalog)
                    self.katalog.raihan_tampil()
            elif pilih == "13":
                if self.stack.top is not None:
                    print("Selesaikan atau undo pesanan sebelum tutup kasir.")
                else:
                    self.laporan.alzufar_laporan(self.riwayat)
                    self.kasir_tutup = True
            elif pilih == "0":
                if self.stack.top is not None:
                    print("Selesaikan atau undo pesanan sebelum keluar.")
                else:
                    self.kasir_tutup = True
            else:
                print("Pilihan tidak valid.")


