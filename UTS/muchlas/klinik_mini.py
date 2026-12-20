from abc import ABC, abstractmethod


class Tugas(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def kerjakan(self):
        pass


class Dokter(Tugas):
    def __init__(self, nama, spesialis):
        super().__init__(nama)
        self.spesialis = spesialis

    def kerjakan(self):
        print(f"Dr. {self.nama} ({self.spesialis}) sedang memeriksa pasien.")


class Perawat(Tugas):
    def __init__(self, nama, shift):
        super().__init__(nama)
        self.shift = shift

    def kerjakan(self):
        print(f"Perawat {self.nama} (shift {self.shift}) sedang merawat pasien.")


if __name__ == "__main__":
    jadwal = [
        Dokter("Budi", "Umum"),
        Perawat("Siti", "Pagi"),
        Dokter("Andi", "Anak"),
    ]

    for tugas in jadwal:
        tugas.kerjakan()
