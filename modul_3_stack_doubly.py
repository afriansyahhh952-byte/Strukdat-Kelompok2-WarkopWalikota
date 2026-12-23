# WARKOP WALIKOTA — KELOMPOK 2
# Raihan: Modul 1 dan Modul 3A
# Al Zufar: Modul 2, Modul 3B dan Modul 4
# Konstruktor __init__ adalah pengecualian nama method khusus Python.

# ===== MODUL 3A — RAIHAN: STACK UNDO =====
# Node menyimpan salinan nilai item, bukan mengubah hubungan katalog.
class RaihanUndoNode:
    def __init__(self, menu, jumlah):
        self.menu = menu
        self.jumlah = jumlah
        self.subtotal = menu.harga * jumlah
        self.next = None

class RaihanUndoStack:
    def __init__(self):
        self.top = None
        self.total = 0

    def raihan_push(self, menu, jumlah):
        node = RaihanUndoNode(menu, jumlah)
        node.next = self.top
        self.top = node
        self.total += node.subtotal

    def raihan_peek(self):
        return self.top

    def raihan_pop(self):
        if self.top is None:
            return None
        node = self.top
        self.top = node.next
        node.next = None
        self.total -= node.subtotal
        return node

    def raihan_undo(self):
        node = self.raihan_pop()
        if node is None:
            return False
        node.menu.stok += node.jumlah
        return True

# ===== MODUL 3B — AL ZUFAR: RIWAYAT STRUK =====
class AlZufarReceiptNode:
    def __init__(self, nomor, items, total):
        self.nomor = nomor
        self.items = items
        self.total = total
        self.status = "Lunas"
        self.prev = None
        self.next = None

class AlZufarReceiptDLL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah = 0

    def alzufar_tambah(self, nomor, items, total):
        node = AlZufarReceiptNode(nomor, items, total)
        if self.tail is None:
            self.head = node
        else:
            node.prev = self.tail
            self.tail.next = node
        self.tail = node
        self.jumlah += 1

    def alzufar_detail(self, node):
        if node is None:
            print("Struk tidak tersedia.")
            return
        print("Struk", node.nomor, node.status, "Total:", node.total)
        p = node.items
        while p is not None:
            print(p.menu.nama, "x", p.jumlah, "=", p.subtotal)
            p = p.next

    def alzufar_riwayat(self):
        p = self.head
        if p is None:
            print("Riwayat kosong.")
        while p is not None:
            self.alzufar_detail(p)
            p = p.next

