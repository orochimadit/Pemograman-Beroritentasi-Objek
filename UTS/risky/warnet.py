from abc import ABC, abstractmethod

class Biaya(ABC):
    @abstractmethod
    def hitung(self) -> int:
        ...

class Komputer(Biaya):
    def __init__(self, nomor: str, tarif_per_jam: int) -> None:
        self.nomor = nomor
        self.tarif_per_jam = tarif_per_jam
        self.terpakai = False

    def hitung(self) -> int:
        return self.tarif_per_jam

class Sesi(Biaya):
    def __init__(self, komputer: Komputer, jam: int) -> None:
        if komputer.terpakai:
            raise ValueError("PC sedang dipakai")
        komputer.terpakai = True
        self.komputer = komputer
        self.jam = jam

    def hitung(self) -> int:
        return self.komputer.hitung() * self.jam

def main() -> None:
    pc1 = Komputer("PC-01", 5000)
    s1 = Sesi(pc1, 3)
    print("Biaya:", s1.hitung())
    try:
        Sesi(pc1, 2)
    except ValueError as e:
        print(e)

main()
