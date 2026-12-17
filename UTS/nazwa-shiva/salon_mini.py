from abc import ABC, abstractmethod

class Layanan(ABC):
    @abstractmethod
    def durasi(self) -> int:
        ...

class Potong(Layanan):
    def durasi(self) -> int:
        return 30

class Creambath(Layanan):
    def durasi(self) -> int:
        return 45

class Jadwal:
    def __init__(self) -> None:
        self.slots = []

    def tambah(self, layanan: Layanan, jam: str) -> None:
        h, m = map(int, jam.split(":"))
        mulai = h * 60 + m
        akhir = mulai + layanan.durasi()
        for s_mulai, s_akhir, _, _ in self.slots:
            if mulai < s_akhir and akhir > s_mulai:
                print(f"Gagal: {type(layanan).__name__} jam {jam} bentrok!")
                return
        self.slots.append((mulai, akhir, jam, layanan))

    def cetak(self) -> None:
        for _, akhir, jam, layanan in self.slots:
            print(f"{jam} - {akhir // 60:02d}:{akhir % 60:02d} | {type(layanan).__name__} ({layanan.durasi()} mnt)")

if __name__ == "__main__":
    jadwal = Jadwal()
    jadwal.tambah(Potong(), "09:00")
    jadwal.tambah(Creambath(), "09:15")  # bentrok -> otomatis ditolak
    jadwal.cetak()
