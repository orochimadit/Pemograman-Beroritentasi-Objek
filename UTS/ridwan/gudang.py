from abc import ABC, abstractmethod


class Stok(ABC):
    @abstractmethod
    def tersedia(self) -> bool:
        ...


class Barang(Stok):
    def __init__(self, kode: str, nama: str, stok: int) -> None:
        self.kode = kode
        self.nama = nama
        self.__stok = stok

    @property
    def stok(self) -> int:
        return self.__stok

    def tersedia(self) -> bool:
        return self.__stok > 0

    def kurangi(self, jumlah: int) -> None:
        if jumlah < 0:
            raise ValueError("Jumlah pengurangan tidak boleh negatif.")
        if self.__stok - jumlah < 0:
            raise ValueError(f"Stok '{self.nama}' tidak cukup (sisa: {self.__stok}, diminta: {jumlah}).")
        self.__stok -= jumlah


class Mutasi(Stok):
    def __init__(self, barang: Barang, jumlah: int) -> None:
        self.barang = barang
        self.jumlah = jumlah

    def tersedia(self) -> bool:
        return self.jumlah >= 0 and self.barang.stok >= self.jumlah


def stok_rendah(gudang: dict[str, Barang], batas: int = 5) -> list[Barang]:
    return [barang for barang in gudang.values() if barang.stok < batas]
