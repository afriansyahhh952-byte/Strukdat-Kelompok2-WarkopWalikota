# WARKOP WALIKOTA — KELOMPOK 2
# Raihan: Modul 1 dan Modul 3A
# Al Zufar: Modul 2, Modul 3B dan Modul 4
# Konstruktor __init__ adalah pengecualian nama method khusus Python.

# ===== MODUL 1 — RAIHAN: KATALOG =====
class RaihanMenuNode:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None

class RaihanMenuLinkedList:
    def __init__(self):
        self.head = None

    def raihan_cari(self, kode):
        p = self.head
        while p is not None:
            if p.kode == kode:
                return p
            p = p.next
        return None

    def raihan_tambah_menu(self, node):
        if self.raihan_cari(node.kode) is not None:
            return False
        if self.head is None:
            self.head = node
        else:
            p = self.head
            while p.next is not None:
                p = p.next
            p.next = node
        return True

    def raihan_insert_after(self, kode, node):
        p = self.raihan_cari(kode)
        if p is None or self.raihan_cari(node.kode) is not None:
            return False
        node.next = p.next
        p.next = node
        return True

    def raihan_tampil(self):
        p = self.head
        while p is not None:
            print(p.kode, p.nama, p.kategori,"Rp", p.harga, "stok:", p.stok)
            p = p.next

