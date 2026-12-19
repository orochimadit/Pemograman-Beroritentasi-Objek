
from abc import ABC, abstractmethod

# Abstract Class
class Peserta(ABC):
    @abstractmethod
    def kategori(self) -> str:
        pass

# Class Balita
class Balita(Peserta):
    def kategori(self) -> str:
        return "Balita"

# Class Ibu Hamil
class IbuHamil(Peserta):
    def kategori(self) -> str:
        return "Ibu Hamil"

# Class Kunjungan
class Kunjungan:
    def __init__(self, peserta: Peserta, tanggal: str, berat: float) -> None:
        self.peserta = peserta
        self.tanggal = tanggal
        self.berat = berat


# Fungsi untuk menampilkan riwayat kunjungan
def riwayat(peserta: Peserta, semua: list[Kunjungan]) -> None:
    # Filter kunjungan milik peserta
    hasil = [
        kunjungan for kunjungan in semua
        if kunjungan.peserta is peserta
    ]

    print(f"\nRiwayat Kunjungan {peserta.kategori()}:")

    if not hasil:
        print("Belum ada riwayat kunjungan.")
        return

    for kunjungan in hasil:
        print(f"Tanggal : {kunjungan.tanggal}")
        print(f"Berat   : {kunjungan.berat} kg")
        print("------------------------")
      
#Program Utama
if __name__ == "__main__":

    # Membuat objek peserta
    balita = Balita()
    ibu = IbuHamil()

    # Menyimpan semua data kunjungan
    semua = [
        Kunjungan(balita, "2026-12-01", 10.5),
        Kunjungan(ibu, "2026-12-02", 55.0),
        Kunjungan(balita, "2026-12-10", 11.0),
        Kunjungan(ibu, "2026-12-15", 56.0),
    ]

    # Menampilkan riwayat masing-masing peserta
    riwayat(balita, semua)
    riwayat(ibu, semua)
