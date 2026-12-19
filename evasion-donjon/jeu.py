"""Les règles du jeu, communes au joueur humain (jalon 1) et à l'agent (jalon 2)."""
import time
import random as rand
from personnage import Personnage
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, MUR, POTION, COFFRE, OBJETS


def combat(heros: Personnage, monstre: Personnage) -> bool:
    """Combat automatique au tour par tour : le héros frappe, puis le monstre riposte
    s'il est encore vivant, jusqu'à ce que l'un des deux meure. On affiche chaque coup.
    Retourne True si le héros a gagné.
    Pour un Guerrier, affichez le calcul de l'armure, par exemple :
        Gobelin inflige 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> Conan (39/40 PV)
    (isinstance(heros, Guerrier) dit si le héros est un Guerrier ; get_armure() donne son armure)."""
    
    # 1) On affiche l'en-tête
    print(f"*** {heros} affronte {monstre} ! ***")
    """Combat au coup par coup. Retourne True si le héros gagne, False sinon."""

    # 2. Tant que le héros ET le monstre sont vivants :
    #    a) le héros frappe :
    #         - degats = heros.attaquer()
    #         - monstre.subir_degats(degats)
    #         - afficher "Conan inflige 6 dégâts -> Gobelin (4/10 PV)"
    #         - si le monstre est mort : afficher " mort !" et sortir de la boucle
    #    b) le monstre riposte (seulement s'il est encore vivant) :
    #         - noter les PV du héros AVANT
    #         - degats = monstre.attaquer()
    #         - heros.subir_degats(degats)
    #         - calculer pv_perdus = PV avant - PV après
    #         - si heros est un Guerrier (isinstance) : afficher le détail
    #           "... inflige 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> ..."
    #           sinon : afficher "... inflige 3 dégâts -> ..."

    while heros.get_pv() > 0 and monstre.get_pv() > 0:
        # Le héros frappe
        degats = heros.attaquer()
        monstre.subir_degats(degats)
        ligne = f"  {heros.get_nom()} inflige {degats} dégâts -> {monstre}"
        if monstre.get_pv() == 0:
            ligne += " mort !"
        print(ligne)

        # Le monstre riposte, seulement s'il est encore vivant
        if monstre.get_pv() > 0: # si le monstre est encore en vie
            degats = monstre.attaquer() # il continue à attaquer
            heros.subir_degats(degats) # ainsi le héro continue à subir des dégâts sur ses PV
            if isinstance(heros, Guerrier): # test : est-c que héros = guerrier ?
                bloques = min(degats, heros.get_armure()) # l'armure arrête les coups mais jamais plus que le coup lui-même
                pv_perdus = degats - bloques
                print(f"  {monstre.get_nom()} inflige {degats} dégâts - {bloques} bloqués par l'armure"
                      f" = {pv_perdus} PV perdus -> {heros}")
            else:
                print(f"  {monstre.get_nom()} inflige {degats} dégâts -> {heros}")
            if heros.get_pv() == 0:
                print(f"  {heros.get_nom()} est mort !")

    return heros.get_pv() > 0

    # 3. Retourner True si le héros est encore vivant, False sinon
    if heros.get_pv() > 0: # att : subir_dêgats ne permet pas au héros d'avoir des PV < 0, donc il faut que PV > 0
        return True # le héros a gagné, la case du monstre est vidée et il y entre ;
    else:
        return False # le héros est mort, il ne rentre donc pas
    pass

def entrer_case_bis(heros, case) -> bool:
    """Le héros veut entrer dans la case `position`. Applique les règles et retourne True
    s'il est entré dans la case :
    - mur : afficher « Aïe, un mur ! », il n'entre pas ;
    - monstre (symbole dans BESTIAIRE => créer le montre) : combat ; s'il gagne, la case est vidée et il entre ;
    - potion : il la boit, la case est vidée, il entre ;
    - sinon (couloir, sortie) : il entre."""
    if case == MUR:
        print("Aïe, un mur !")
        return False

    if case == COFFRE:
        print("Oh un Coffre !")
        numero = rand.randint(0,len(OBJETS)-1)
        #print(list(OBJETS.keys()))
        item: str = list(OBJETS.keys())[numero]
        print(f"Vous avez trouvé {OBJETS[item][0]} {OBJETS[item][2]}")
        heros.ajouter_item(item,OBJETS[item])
        return True

    if case in BESTIAIRE:
        monstre = creer_monstre(case)
        if combat(heros, monstre):
            return True
        return False

    if case == POTION:
        heros.boire_potion()
        return True

    return True

def entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int]) -> bool:
    l, c = position #ligne, colonne
    case = labyrinthe.get_case(l, c)
    result = entrer_case_bis(heros, case)
    if result == True :
        labyrinthe.vider_case(l, c)
    return result