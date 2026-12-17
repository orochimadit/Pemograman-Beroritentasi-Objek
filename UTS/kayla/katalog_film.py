from abc import ABC, abstractmethod

class Tontonan(ABC):
    @abstractmethod
    def durasi(self) -> int:
        ...

class Film(Tontonan):
    def __init__(self, judul: str, menit: int, rating: float) -> None:
        self.judul = judul
        self.menit = menit
        self.rating = rating

    def durasi(self) -> int:
        return self.menit

class Serial(Tontonan):
    def __init__(self, judul: str, episode: int, menit_per_ep: int, rating: float) -> None:
        self.judul = judul
        self.episode = episode
        self.menit_per_ep = menit_per_ep
        self.rating = rating

    def durasi(self) -> int:
        return self.episode * self.menit_per_ep

def urutkan_rating(daftar: list[Tontonan]) -> list[Tontonan]:
    return sorted(daftar, key=lambda t: t.rating, reverse=True)
