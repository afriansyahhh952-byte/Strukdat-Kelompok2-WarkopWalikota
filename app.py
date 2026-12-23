# WARKOP WALIKOTA — KELOMPOK 2
# Raihan: Modul 1 dan Modul 3A
# Al Zufar: Modul 2, Modul 3B dan Modul 4
# Konstruktor __init__ adalah pengecualian nama method khusus Python.

# Jalankan: python app.py
# exec memuat empat file modul tanpa import, sesuai batasan tugas.
# Seluruh modul berbagi namespace; urutan pemuatan harus dipertahankan.
raihan_folder = __file__.replace("\\", "/").rsplit("/", 1)
raihan_prefix = raihan_folder[0] + "/" if len(raihan_folder) == 2 else ""
for raihan_file in ("modul_1_linked_list.py", "modul_2_queue.py", "modul_3_stack_doubly.py", "modul_4_sort_file.py", "integrasi_kasir.py"):
    with open(raihan_prefix + raihan_file, encoding="utf-8") as raihan_sumber:
        exec(compile(raihan_sumber.read(), raihan_prefix + raihan_file, "exec"))

if __name__ == "__main__":
    RaihanKasir().raihan_jalankan()
