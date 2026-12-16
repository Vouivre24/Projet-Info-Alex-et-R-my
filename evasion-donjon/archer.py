import random

from personnage import Personnage


class Archer(Personnage):
    """Tire des flèches (10 dégâts si le tir réussit). Sans flèche : coup de dague (2 dégâts)."""

    def __init__(self, nom: str, pv: int, dexterite: float, fleches: int) -> None:
        super().__init__(nom, pv)
        self._dexterite: float = dexterite
        self._fleches: int = fleches
        pass

    def get_fleches(self) -> int:
        return self._fleches
        pass

    def attaquer(self) -> int:
        if self._fleches > 0:
            self._fleches -= 1
            if random.random() < self._dexterite:
                return 10
            return 0
        return 2
        pass

    def __str__(self) -> str:
        # Exemple : "Robin (40/40 PV) [15 flèches]"  ->  super().__str__() donne déjà le début !
        return f"{super().__str__()} [{self._fleches} flèches]"
        pass
