from abc import ABC, abstractmethod
class Pesanan(ABC):
    @abstractmethod
    def total(self) -> int: ...
class Lauk(Pesanan):
    def __init__(self, nama: str, harga: int, porsi: int) -> None:
        if porsi <= 0 or harga <= 0: raise ValueError("porsi dan harga harus lebih dari 0")
        self.nama, self.harga, self.porsi = nama, harga, porsi
    def total(self) -> int:
        return self.harga * self.porsi
class Paket(Pesanan):
    def __init__(self, nama: str, porsi: int) -> None:
        if porsi <= 0: raise ValueError("porsi harus lebih dari 0")
        self.nama, self.porsi, self.daftar_lauk = nama, porsi, []
    def tambah_lauk(self, lauk: Lauk):
        self.daftar_lauk.append(lauk)
    def total(self) -> int:
        return sum(l.total() for l in self.daftar_lauk) * self.porsi
