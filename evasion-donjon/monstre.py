import random
from personnage import Personnage, BESTIAIRE


class Monstre(Personnage):
    """Un monstre inflige des dégâts aléatoires entre degats_min et degats_max."""

    def __init__(self, nom: str, pv: int, degats_min: int, degats_max: int, inventaire: dict) -> None:
        # 1. Appeler le constructeur du parent avec le nom et les PV
        super().__init__(nom, pv, inventaire)
        # 2. Stocker les deux attributs propres au monstre (protégés, avec leur type)
        # Les attributs degats_min et degats_max sont protégés, d'ou le '_' devant
        self._degats_min: int = degats_min
        self._degats_max: int = degats_max

    def get_degats_max(self) -> int:
        # Ici on utilise le principe d'encapsulation, afin d'atteindre une donnée qui est normalement protégée
        return self._degats_max

    def attaquer(self) -> int:
        return random.randint(self._degats_min, self._degats_max) # prendre un nb entier random entre degats_min et degats_max


# Le bestiaire : symbole sur la carte -> (nom, PV, dégâts min, dégâts max)
#BESTIAIRE: dict[str, tuple[str, int, int, int]] = {
#    "G": ("Gobelin", 10, 1, 4),
#    "K": ("Squelette", 15, 2, 6),
#    "D": ("Dragon", 35, 4, 9),
#}

# Fonction fournie, pas besoin de la modifier
def creer_monstre(symbole: str) -> Monstre:
    """Crée le monstre correspondant à un symbole de la carte. Exemple : creer_monstre("G") -> un Gobelin."""
    nom, pv, degats_min, degats_max = BESTIAIRE[symbole]
    return Monstre(nom, pv, degats_min, degats_max, {})
