import random

from personnage import Personnage


class Archer(Personnage):
    """Tire des flèches (10 dégâts si le tir réussit). Sans flèche : coup de dague (2 dégâts)."""

    def __init__(self, nom: str, pv: int, dexterite: float, fleches: int, inventaire: dict) -> None:
        # on transmet au constructeur de la classe parent les données dont elle a besoin pour créer et valider ses propres nom, pv
        super().__init__(nom, pv, inventaire)
        self._dexterite: float = dexterite
        self._fleches: int = fleches
        pass

    def get_fleches(self) -> int: # getter : on ne peut pas directement lire fleches car c'est une donnée protégée, 
        # donc on ne peut pas la lire directement depuis l'extérieur de la classe, on définit l'attribut des flèches
        return self._fleches
        pass

    def attaquer(self) -> int:
        # Fiche consigne : consomme une flèche : touche (10 dégâts) avec une probabilité égale à sa dextérité, sinon 0 ; sans flèche : coup de dague (2 dégâts)
        # est-ce que l'archeur a encore au moins 1 flèche : Oui / Non
        # Si OUI, il tire avec la flèche, donc il perd une flèche (-1), même si le tir est raté
            # Si OUI : le nombre au hasard tiré est inférieur à la dextérité définie, et que la règle est donc respectée, le tir fait 10 dégâts (car tir réussi)
            # Si NON : la règle n'est pas respectée, règle non respectée -> tir râté -> dégâts = 0
        # Si NON, il met un coup de dague = 2 dégâts
        if self._fleches > 0:
            self._fleches -= 1
            if random.random() < self._dexterite:
                return 10
            return 0
        return 2
        pass

    def __str__(self) -> str:
        # Fonction d'affichage : Exemple : "Robin (40/40 PV) [15 flèches]"  ->  super().__str__() donne déjà le début !
        return f"{super().__str__()} [{self._fleches} flèches]"
        pass
