from abc import ABC, abstractmethod

# Antarmuka (Interface)
class Tugas(ABC):
    @abstractmethod
    def deskripsi(self) -> str:
        pass

# Kelas Dokter
class Dokter(Tugas):
    def __init__(self, nama: str):
        self.nama = nama

    def deskripsi(self) -> str:
        return f"Dr. {self.nama}: Memeriksa pasien & meresepkan obat"

    def vaksinasi(self) -> str:
        return f"Dr. {self.nama}: Memberikan vaksin"

# Kelas Perawat
class Perawat(Tugas):
    def __init__(self, nama: str):
        self.nama = nama

    def deskripsi(self) -> str:
        return f"Perawat {self.nama}: Mengukur tensi & merawat luka"

# Cetak jadwal & jalankan tugas
jadwal = [Dokter("Andi"), Perawat("Budi")]
for staf in jadwal:
    print(staf.deskripsi())
print(jadwal[0].vaksinasi())
