# UTS PBO - WELLA - Toko Bunga Mini
# Nama: Wella
# Konsep: Inheritance + Composition

class Bunga:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def info(self):
        return f"{self.nama} - Rp{self.harga} | Stok: {self.stok}"

    def jual(self, jumlah):
        if jumlah <= self.stok:
            self.stok -= jumlah
            return f"Berhasil jual {jumlah} {self.nama}"
        return f"Stok {self.nama} tidak cukup!"

# INHERITANCE: BungaMawar adalah Bunga (is-a)
class BungaMawar(Bunga):
    def __init__(self, harga, stok, warna):
        super().__init__("Mawar", harga, stok)
        self.warna = warna

    def info(self):
        return f"Mawar ({self.warna}) - Rp{self.harga} | Stok: {self.stok}"

# INHERITANCE: BungaTulip adalah Bunga (is-a)
class BungaTulip(Bunga):
    def __init__(self, harga, stok):
        super().__init__("Tulip", harga, stok)

# COMPOSITION: TokoBunga PUNYA daftar Bunga (has-a)
class TokoBunga:
    def __init__(self, nama_toko):
        self.nama_toko = nama_toko
        self.daftar_bunga = []  # Composition: toko menyimpan objek Bunga

    def tambah_bunga(self, bunga):
        self.daftar_bunga.append(bunga)
        print(f"{bunga.nama} ditambahkan ke {self.nama_toko}")

    def tampilkan_semua(self):
        print(f"\n=== {self.nama_toko} ===")
        for bunga in self.daftar_bunga:
            print(bunga.info())

    def total_nilai_stok(self):
        total = sum(b.harga * b.stok for b in self.daftar_bunga)
        return total

# Program utama
if __name__ == "__main__":
    toko = TokoBunga("Toko Bunga Wella")

    mawar = BungaMawar(harga=15000, stok=10, warna="Merah")
    tulip = BungaTulip(harga=20000, stok=5)
    matahari = Bunga("Matahari", 12000, 8)

    toko.tambah_bunga(mawar)
    toko.tambah_bunga(tulip)
    toko.tambah_bunga(matahari)

    toko.tampilkan_semua()
    print(f"\nTotal nilai stok: Rp{toko.total_nilai_stok()}")
    print(mawar.jual(2))
    toko.tampilkan_semua()
