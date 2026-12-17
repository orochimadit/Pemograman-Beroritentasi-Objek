from abc import ABC, abstractmethod
class Item(ABC):
    @abstractmethod
    def harga(self): pass
    @abstractmethod
    def info(self): pass
class Bunga(Item):
    def __init__(self,n,h,s): self.nama=n; self._h=h; self.stok=s
    def harga(self): return self._h
    def info(self): return f"{self.nama} Rp{self._h} Stok:{self.stok}"
class BungaMawar(Bunga):
    def __init__(self,h,s): super().__init__("Mawar",h,s)
class BungaTulip(Bunga):
    def __init__(self,h,s): super().__init__("Tulip",h,s)
class Buket(Item):
    def __init__(self,n,daftar): self.nama=n; self.daftar=daftar
    def harga(self): return sum(b.harga() for b in self.daftar)
    def info(self): return f"Buket {self.nama} Rp{self.harga()} Isi:{','.join(b.nama for b in self.daftar)}"
class TokoBunga:
    def __init__(self,n): self.nama=n; self.daftar=[]
    def tambah(self,i): self.daftar.append(i)
    def tampilkan(self):
        print(f"== {self.nama} =="); [print(i.info()) for i in self.daftar]
toko=TokoBunga("Toko Bunga Wella")
toko.tambah(BungaMawar(15000,10))
toko.tambah(BungaTulip(12000,8))
toko.tambah(Buket("Romantis",[BungaMawar(15000,1),BungaTulip(12000,1)]))
toko.tampilkan()
