# WARKOP WALIKOTA — KELOMPOK 2
# Raihan: Modul 1 dan Modul 3A
# Al Zufar: Modul 2, Modul 3B dan Modul 4
# Konstruktor __init__ adalah pengecualian nama method khusus Python.

# ===== MODUL 2 — AL ZUFAR: QUEUE DAPUR =====
# Satu item pesanan menjadi satu node antrean. FIFO dalam kategori.
class AlZufarKitchenNode:
    def __init__(self, nomor, nama, kategori, jumlah):
        self.nomor = nomor
        self.nama = nama
        self.kategori = kategori
        self.jumlah = jumlah
        self.next = None

class AlZufarKitchenQueue:
    def __init__(self):
        self.head = None
        self.tail = None

    def alzufar_enqueue(self, nomor, nama, kategori, jumlah):
        node = AlZufarKitchenNode(nomor, nama, kategori, jumlah)
        if self.head is None:
            self.head = node
            self.tail = node
        elif kategori == "Minuman":
            # Lewati semua minuman lama agar FIFO tetap terjaga.
            if self.head.kategori == "Makanan":
                node.next = self.head
                self.head = node
            else:
                p = self.head
                while p.next is not None and p.next.kategori == "Minuman":
                    p = p.next
                node.next = p.next
                p.next = node
                if node.next is None:
                    self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def alzufar_peek(self):
        return self.head

    def alzufar_dequeue(self):
        if self.head is None:
            return None
        node = self.head
        self.head = node.next
        node.next = None
        if self.head is None:
            self.tail = None
        return node

    def alzufar_tampil(self):
        p = self.head
        if p is None:
            print("tidak ada Antrean di dapur.")
        while p is not None:
            print(p.nomor, p.nama, p.kategori, "jumlah:", p.jumlah)
            p = p.next

