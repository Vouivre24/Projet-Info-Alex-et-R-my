from personnage import Personnage

class Guerrier(Personnage):
    """Frappe fort (autant que sa force) et son armure absorbe une partie des coups."""

    def __init__(self, nom: str, pv: int, force: int, inventaire: dict, armure: int = 2) -> None:
        super().__init__(nom, pv, inventaire)       # le parent s'occupe du nom et des PV
        self._force: int = force
        self._armure: int = armure
        self.rage = 0

    def get_force(self) -> int:
        return self._force

    def get_armure(self) -> int:
        return self._armure

    def attaquer(self) -> int:
        return self.get_force() + self.rage

    def subir_degats(self, degats: int) -> None:
        degats = degats - self.get_armure()
        if degats <= 0 :
            super().subir_degats(0)
        else :
            super().subir_degats(degats)

    def __str__(self) -> str:
        # Exemple : "Merlin (30/30 PV) [40 mana]"
        return f"{self.get_nom()} ({self.get_pv()}/{self._pv_max}) [{self.get_force()} force]"
