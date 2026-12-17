from abc import ABC, abstractmethod

class Pembayaran(ABC):
    @abstractmethod
    def biayaAdmin(self, total: int) -> int:
        ...

class TransferBank(Pembayaran):
    def biayaAdmin(self, total: int) -> int:
        return 4000

class COD(Pembayaran):
    def biayaAdmin(self, total: int) -> int:
        return int(total * 0.02)

def total_pesanan(harga: int, qty: int, bayar: Pembayaran) -> int:
    subtotal = harga * qty
    return subtotal + bayar.biayaAdmin(subtotal)
