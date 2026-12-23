# ============================================================
# WARKOP WALIKOTA - Kasir & Antrean Dapur (Kelompok 3)
# Pembagian modul (kelompok 2 anggota):
#   Farel : Modul 1 (Circular Singly Linked List) + Modul 3A (Stack Undo)
#   Dalu  : Modul 2 (Priority Queue Dapur) + Modul 3B (DLL Struk)
#           + Modul 4 (Insertion Sort + File I/O)
# ============================================================


def farel_rupiah(angka):
    return "Rp " + f"{angka:,}".replace(",", ".")


def farel_input_angka(pesan):
    while True:
        teks = input(pesan).strip()
        if teks.isdecimal():
            return int(teks)
        print("Masukkan angka bulat (0 atau lebih).")


# ==================== MODUL 1 (Farel) ====================
class FarelNodeMenu:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None


class FarelMenuLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def farel_tambah_menu(self, kode, nama, kategori, harga, stok):
        baru = FarelNodeMenu(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = baru
            self.tail = baru
        else:
            self.tail.next = baru
            self.tail = baru
        self.tail.next = self.head  # sifat circular: tail menunjuk head

    def farel_cari_menu(self, kode):
        if self.head is None:
            return None
        bantu = self.head
        while True:
            if bantu.kode == kode:
                return bantu
            bantu = bantu.next
            if bantu is self.head:  # sudah satu putaran
                return None

    def farel_tampilkan_menu(self):
        print("\nKode | Nama Menu                 | Kategori | Harga     | Stok")
        if self.head is None:
            return
        bantu = self.head
        while True:
            print(f"{bantu.kode:<4} | {bantu.nama:<25} | {bantu.kategori:<8} | "
                  f"{farel_rupiah(bantu.harga):<9} | {bantu.stok}")
            bantu = bantu.next
            if bantu is self.head:
                break

    def farel_kurangi_stok(self, node, jumlah):
        if jumlah <= 0 or jumlah > node.stok:
            return False
        node.stok -= jumlah
        return True

    def farel_kembalikan_stok(self, kode, jumlah):
        node = self.farel_cari_menu(kode)
        if node is not None:
            node.stok += jumlah


