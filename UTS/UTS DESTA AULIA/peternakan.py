from abc import ABC, abstractmethod


class Produksi(ABC):
    @abstractmethod
    def hasil(self) -> str:
        ...


class Sapi(Produksi):
    def hasil(self) -> str:
        return "susu 12 L/hari"

    def pakan(self) -> float:
        # kebutuhan pakan per ekor per hari (kg)
        return 15.0


class Ayam(Produksi):
    def hasil(self) -> str:
        return "telur 1 butir/hari"

    def pakan(self) -> float:
        # kebutuhan pakan per ekor per hari (kg)
        return 0.12


if __name__ == "__main__":
    for hewan in (Sapi(), Ayam()):
        nama = type(hewan).__name__
        print(f"{nama}: {hewan.hasil()}, pakan {hewan.pakan()} kg/hari")
