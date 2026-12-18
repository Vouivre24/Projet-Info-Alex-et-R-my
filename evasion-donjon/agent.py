"""JALON 2 : un agent qui connaît toute la carte et joue tout seul (toujours un Guerrier)."""
import math
import time

from jeu import entrer_case
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, POTION, SORTIE
from noeud import Noeud


class Agent:
    def __init__(self, heros: Guerrier, labyrinthe: Labyrinthe) -> None:
        self._heros: Guerrier = heros
        self._labyrinthe: Labyrinthe = labyrinthe

    def construire_arbre(self, a_eviter: list[tuple[int, int]] | None = None) -> Noeud: # la méthode retourne la racine de l'arbre
        """Arbre des chemins en largeur. Les cases de a_eviter sont traitées comme des murs."""
        if a_eviter is None: # créée une seule fois pour éviter les répétitions
            a_eviter = []
        racine = Noeud(self._labyrinthe.get_depart(), None) # la racine n'a pas de paeent -> None, self._labyrinthe -> donne la position H du fichier (l,c) 
        deja_vu: list[tuple[int, int]] = [racine.get_position()]
        file: list[Noeud] = [racine] # C'est la file d'attente du parcours en largeur : la liste des nœuds qu'il reste à traiter. file ne contient qu'1 seul élément : racine
        while file != []:
            node = file.pop(0)
            for voisin in self._labyrinthe.voisins(node.get_position()): # donne la case du nœud que l'on vient de défiler, un tuple (ligne, colonne) + retourne la liste des cases voisines (nord, sud, ouest, est) qui ne sont pas des murs
                if voisin not in deja_vu and voisin not in a_eviter:   # la seule condition ajoutée
                    enfant = Noeud(voisin, node)
                    node.ajouter_enfant(enfant)
                    deja_vu.append(voisin)
                    file.append(enfant)
        return racine

    def chercher_sortie(self, racine: Noeud) -> Noeud | None:
        """Parcours en largeur : retourne le premier nœud sur la SORTIE, None s'il n'y en a pas."""
        file: list[Noeud] = [racine]
        while file != []:
            node = file.pop(0) # retire le premier élément et retourne la liste modifiée (sans 1er élément)
            ligne, colonne = node.get_position()
            if self._labyrinthe.get_case(ligne, colonne) == SORTIE:
                return node
            for enfant in node.get_enfants():
                file.append(enfant)
        return None

    def plus_court_chemin(self, a_eviter: list[tuple[int, int]] | None = None) -> list[tuple[int, int]]:
        """Chemin du départ à la sortie ([] si pas de chemin)."""
        racine = self.construire_arbre(a_eviter)
        node = self.chercher_sortie(racine)
        if node is None:
            return []
        chemin: list[tuple[int, int]] = []
        while node is not None:                 # on remonte jusqu'à la racine (parent None)
            chemin.insert(0, node.get_position())
            node = node.get_parent()
        return chemin

    def suivre(self, chemin: list[tuple[int, int]], pause: float = 0.2) -> None:
        """Joue le chemin avec entrer_case(). S'arrête si le héros meurt ou atteint la sortie."""
        if chemin == []:
            print("Aucun chemin à suivre.")
            return
        for destination in chemin:
            est_entre = entrer_case(self._heros, self._labyrinthe, destination) #L'agent essaie d'entrer dans la case destination, avec exactement la même fonction que le joueur dans jouer(). Le sujet demande « avec bien sûr les mêmes règles que le joueur ». Le résultat est rangé dans est_entre, un booléen.
            if self._heros.get_pv() <= 0:       # on teste la mort même si entrer_case a retourné False
                print("GAME OVER")
                return
            if not est_entre:
                print("L'agent est bloqué.")
                return
            self._labyrinthe.afficher(destination)
            print(self._heros)
            if self._labyrinthe.get_case(destination[0], destination[1]) == SORTIE:
                print("VICTOIRE !")
                return
            time.sleep(pause)

    # ---------------- Étape 6 : le chemin sûr ----------------

    def pertes_au_pire(self, symbole: str) -> int:
        """PV perdus contre ce monstre s'il frappe toujours au maximum."""
        monstre = creer_monstre(symbole)
        ripostes = math.ceil(monstre.get_pv() / self._heros.get_force()) - 1
        par_riposte = max(0, monstre.get_degats_max() - self._heros.get_armure())
        return ripostes * par_riposte # combien de fois l monstre peut mourir * combien de PV le guerrier perd à chaque coup du monstre, au pire

    def pv_au_pire(self, chemin: list[tuple[int, int]]) -> int:
        """PV restants à la sortie au pire ; 0 si le guerrier meurt en route."""
        pv = self._heros.get_pv()
        pv_max = self._heros.get_pv_max()
        for ligne, colonne in chemin:
            case = self._labyrinthe.get_case(ligne, colonne)
            if case in BESTIAIRE:
                pv -= self.pertes_au_pire(case)
                if pv <= 0:
                    return 0
            elif case == POTION:
                pv = min(pv_max, pv + 15)
        return pv
