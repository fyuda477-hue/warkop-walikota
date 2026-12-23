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


# ==================== MODUL 3A (Farel) ====================
class FarelNodeItem:
    def __init__(self, kode, nama, kategori, harga, jumlah):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.jumlah = jumlah
        self.next = None  # menunjuk item di bawahnya


class FarelStackPesanan:
    def __init__(self):
        self.top = None

    def farel_kosong(self):
        return self.top is None

    def farel_push(self, menu, jumlah):
        baru = FarelNodeItem(menu.kode, menu.nama, menu.kategori, menu.harga, jumlah)
        baru.next = self.top
        self.top = baru

    def farel_pop(self):
        if self.farel_kosong():
            return None
        keluar = self.top
        self.top = keluar.next
        keluar.next = None
        return keluar

    def farel_total(self):
        total = 0
        bantu = self.top
        while bantu is not None:
            total += bantu.harga * bantu.jumlah
            bantu = bantu.next
        return total

    def farel_tampilkan(self):
        if self.farel_kosong():
            print("Keranjang kosong.")
            return
        bantu = self.top
        while bantu is not None:
            print(f"  {bantu.nama} x{bantu.jumlah} = {farel_rupiah(bantu.harga * bantu.jumlah)}")
            bantu = bantu.next
        print("  TOTAL:", farel_rupiah(self.farel_total()))


# ==================== MODUL 2 (Dalu) ====================
class DaluNodeAntrean:
    def __init__(self, nomor, pelanggan, item_head, total):
        self.nomor = nomor
        self.pelanggan = pelanggan
        self.item_head = item_head
        self.total = total
        self.vip = total > 50000  # aturan Kelompok 3
        self.next = None


class DaluQueueDapur:
    def __init__(self):
        self.head = None
        self.tail = None

    def dalu_kosong(self):
        return self.head is None

    def dalu_enqueue(self, nomor, pelanggan, item_head, total):
        baru = DaluNodeAntrean(nomor, pelanggan, item_head, total)
        if self.head is None:
            self.head = baru
            self.tail = baru
        elif not baru.vip:
            self.tail.next = baru
            self.tail = baru
        elif not self.head.vip:
            baru.next = self.head  # VIP pertama maju ke depan
            self.head = baru
        else:
            # sesama VIP tetap FIFO: sisipkan setelah VIP terakhir
            bantu = self.head
            while bantu.next is not None and bantu.next.vip:
                bantu = bantu.next
            baru.next = bantu.next
            bantu.next = baru
            if baru.next is None:
                self.tail = baru
        return baru

    def dalu_dequeue(self):
        if self.dalu_kosong():
            return None
        keluar = self.head
        self.head = keluar.next
        if self.head is None:
            self.tail = None
        keluar.next = None
        return keluar

    def dalu_peek(self):
        return self.head

    def dalu_tampilkan_antrean(self):
        if self.dalu_kosong():
            print("Antrean dapur kosong.")
            return
        bantu = self.head
        while bantu is not None:
            label = "VIP" if bantu.vip else "Reguler"
            print(f"#{bantu.nomor} {bantu.pelanggan} [{label}] {farel_rupiah(bantu.total)}")
            item = bantu.item_head
            while item is not None:
                print(f"     - {item.nama} x{item.jumlah}")
                item = item.next
            bantu = bantu.next


# ==================== MODUL 3B (Dalu) ====================
class DaluNodeStruk:
    def __init__(self, nomor, pelanggan, item_head, total, bayar):
        self.nomor = nomor
        self.pelanggan = pelanggan
        self.item_head = item_head
        self.total = total
        self.bayar = bayar
        self.prev = None
        self.next = None


class DaluRiwayatDLL:
    def __init__(self):
        self.head = None
        self.tail = None

    def dalu_tambah_struk(self, nomor, pelanggan, item_head, total, bayar):
        baru = DaluNodeStruk(nomor, pelanggan, item_head, total, bayar)
        if self.head is None:
            self.head = baru
            self.tail = baru
        else:
            baru.prev = self.tail
            self.tail.next = baru
            self.tail = baru
        return baru

    def dalu_cetak_struk(self, struk):
        print(f"\n--- STRUK #{struk.nomor} | {struk.pelanggan} ---")
        item = struk.item_head
        while item is not None:
            print(f"{item.nama} x{item.jumlah} = {farel_rupiah(item.harga * item.jumlah)}")
            item = item.next
        print("Total  :", farel_rupiah(struk.total))
        print("Bayar  :", farel_rupiah(struk.bayar))
        print("Kembali:", farel_rupiah(struk.bayar - struk.total))

    def dalu_navigasi(self):
        if self.head is None:
            print("Belum ada struk.")
            return
        sekarang = self.tail
        while True:
            self.dalu_cetak_struk(sekarang)
            arah = input("[p] sebelumnya, [n] berikutnya, [q] keluar: ").strip().lower()
            if arah == "q":
                return
            elif arah == "p" and sekarang.prev is not None:
                sekarang = sekarang.prev
            elif arah == "n" and sekarang.next is not None:
                sekarang = sekarang.next
            else:
                print("Tidak bisa ke arah itu.")


# ==================== MODUL 4 (Dalu) ====================
class DaluNodeUrut:
    def __init__(self, data):
        self.data = data
        self.next = None


class DaluSorter:
    def dalu_sisipkan(self, head, data, harus_di_depan):
        # Inti Insertion Sort: cari posisi yang tepat, lalu sambung pointer
        baru = DaluNodeUrut(data)
        if head is None or harus_di_depan(data, head.data):
            baru.next = head
            return baru
        bantu = head
        while bantu.next is not None and not harus_di_depan(data, bantu.next.data):
            bantu = bantu.next
        baru.next = bantu.next
        bantu.next = baru
        return head

    def dalu_nama_lebih_awal(self, a, b):
        return a.nama.lower() < b.nama.lower()  # A-Z

    def dalu_omzet_lebih_besar(self, a, b):
        return a.total > b.total  # terbesar dulu

    def dalu_urutkan_menu(self, katalog):
        hasil = None
        bantu = katalog.head
        while bantu is not None:
            hasil = self.dalu_sisipkan(hasil, bantu, self.dalu_nama_lebih_awal)
            bantu = bantu.next
            if bantu is katalog.head:  # hentikan putaran circular
                break
        return hasil

    def dalu_urutkan_omzet(self, riwayat):
        hasil = None
        bantu = riwayat.head
        while bantu is not None:
            hasil = self.dalu_sisipkan(hasil, bantu, self.dalu_omzet_lebih_besar)
            bantu = bantu.next
        return hasil

    def dalu_tampilkan_menu_urut(self, katalog):
        print("\n=== MENU URUT NAMA (A-Z) ===")
        bantu = self.dalu_urutkan_menu(katalog)
        while bantu is not None:
            menu = bantu.data
            print(f"{menu.kode} | {menu.nama:<25} | {farel_rupiah(menu.harga)} | stok {menu.stok}")
            bantu = bantu.next

    def dalu_simpan_laporan(self, riwayat, nama_file="laporan_warkop_walikota.txt"):
        isi = "LAPORAN WARKOP WALIKOTA (Omzet Terbesar)\n" + "=" * 45 + "\n"
        total_omzet = 0
        jumlah = 0
        bantu = self.dalu_urutkan_omzet(riwayat)
        while bantu is not None:
            struk = bantu.data
            jumlah += 1
            total_omzet += struk.total
            isi += f"{jumlah}. Struk #{struk.nomor} | {struk.pelanggan} | {farel_rupiah(struk.total)}\n"
            item = struk.item_head
            while item is not None:
                isi += f"     - {item.nama} x{item.jumlah}\n"
                item = item.next
            bantu = bantu.next
        isi += "=" * 45 + "\n"
        isi += f"Jumlah transaksi: {jumlah}\nTotal omzet: {farel_rupiah(total_omzet)}\n"
        with open(nama_file, "w", encoding="utf-8") as berkas:
            berkas.write(isi)
        print("\n" + isi)
        print("Laporan disimpan ke", nama_file)


# ==================== PROGRAM UTAMA ====================
def farel_tambah_pesanan(katalog, keranjang):
    katalog.farel_tampilkan_menu()
    menu = katalog.farel_cari_menu(farel_input_angka("Kode menu: "))
    if menu is None:
        print("Menu tidak ditemukan.")
        return
    jumlah = farel_input_angka("Jumlah porsi: ")
    if katalog.farel_kurangi_stok(menu, jumlah):
        keranjang.farel_push(menu, jumlah)
        print("Masuk keranjang.")
    else:
        print("Jumlah tidak valid atau stok tidak cukup.")


def farel_undo(katalog, keranjang):
    item = keranjang.farel_pop()
    if item is None:
        print("Tidak ada yang bisa di-undo.")
        return
    katalog.farel_kembalikan_stok(item.kode, item.jumlah)
    print(f"Dibatalkan: {item.nama} x{item.jumlah}")


