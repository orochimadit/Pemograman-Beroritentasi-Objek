from abc import ABC, abstractmethod


class Serangan(ABC):
    @abstractmethod
    def damage(self) -> int:
        ...


class Ksatria(Serangan):
    def __init__(self, hp: int = 100) -> None:
        self.__hp = hp

    @property
    def hp(self) -> int:
        return self.__hp

    def damage(self) -> int:
        return 15

    def terima(self, dmg: int) -> None:
        if dmg > 0:
            self.__hp = max(0, self.__hp - dmg)


class Penyihir(Serangan):
    def __init__(self, hp: int = 80) -> None:
        self.__hp = hp

    @property
    def hp(self) -> int:
        return self.__hp

    def damage(self) -> int:
        return 25

    def terima(self, dmg: int) -> None:
        if dmg > 0:
            self.__hp = max(0, self.__hp - dmg)
