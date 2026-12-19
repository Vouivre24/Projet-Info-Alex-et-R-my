from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana: int, inventaire: dict) -> None:
        # À COMPLÉTER : attributs _mana et _mana_max (le mana de départ est aussi le maximum)
        super().__init__(nom,pv,inventaire)
        self._mana_max : int = mana
        self.mana : int = mana

    def get_mana(self) -> int:
        return self.mana

    def attaquer(self) -> int:
        if self.get_mana() >= 5 :
            self.mana -= 5
            return 12
        
        return 2

    def boire_potion(self) -> None:
        self.mana = self._mana_max
        super().boire_potion()

    def __str__(self) -> str:
        # Exemple : "Merlin (30/30 PV) [40 mana]"
        return f"{self.get_nom()} ({self.get_pv()}/{self._pv_max}) [{self.get_mana()} mana]"
