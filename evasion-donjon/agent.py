"""JALON 2 : un agent qui connaît toute la carte et joue tout seul (toujours un Guerrier)."""
import math
import time
from jeu import entrer_case
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, POTION, SORTIE, DEPART
from noeud import Noeud


class Agent:
    def __init__(self, heros: Guerrier, labyrinthe: Labyrinthe) -> None:
        self._heros: Guerrier = heros
        self._labyrinthe: Labyrinthe = labyrinthe

    def construire_arbre(self) -> Noeud:
        """Construit l'arbre des chemins, niveau par niveau, à partir du départ (la racine).
        Chaque case n'apparaît qu'UNE fois dans l'arbre (voir le pseudo-code dans le sujet).
        Étape 6 : les cases dont le symbole est dans `eviter` sont traitées comme des murs."""
        racine = Noeud(self._labyrinthe.get_depart(), None)
        deja_vu: list[tuple[int, int]] = [racine.get_position()]
        file: list[Noeud] = [racine]          # la file du TD9-10 : enfiler = append, défiler = pop(0)
        while file != [] :
            node: Noeud = file.pop(0)
            voisin: list[tuple[int,int]] = self._labyrinthe.voisin(node.get_position()) # Récupère chaque élément de la liste des voisins accessible
            for C in voisin :
                if C not in deja_vu :
                    enfant: Noeud = Noeud(C,node)
                    file.append(enfant)
                    deja_vu.append(C)
                    node.ajouter_enfant(enfant)
        return racine

    def chercher_sortie(self, racine: Noeud) -> Noeud | None:
        """Parcours en largeur de l'arbre, comme affichage_largeur() au TD9-10, mais au lieu d'afficher
        chaque nœud, on s'arrête au premier nœud qui est sur la SORTIE et on le retourne.
        None si la sortie n'est pas dans l'arbre."""
        node = racine
        file: list[Noeud] = [racine]
        while self._labyrinthe.get_case(node.get_position()[0],node.get_position()[1]) != SORTIE :
            node = file.pop(0)
            for X in node.get_enfants():
                file.append(X)
        #print("position",node.get_position())
        return node #Noeud de la sortie

    def plus_court_chemin(self) -> list[tuple[int, int]]:
        """Construit l'arbre, cherche le nœud de la sortie, puis remonte de parent en parent
        jusqu'à la racine. Retourne la liste des positions, du départ à la sortie ([] si pas de chemin)."""
        Racine = self.construire_arbre()
        PorteSortie: Noeud = self.chercher_sortie(Racine)
        node = PorteSortie
        #print("parent",self._labyrinthe.get_case(node.get_parent().get_position()[0],node.get_parent().get_position()[1]))
        l,c = node.get_parent().get_position()[0],node.get_parent().get_position()[1]
        Chemin = [node.get_position()]
        if PorteSortie != None :
            while node.get_parent() != None :
                l,c = node.get_parent().get_position()[0],node.get_parent().get_position()[1]
                Chemin.insert(0,(l,c))
                node = node.get_parent()
            #print(Chemin, len(Chemin))
            return Chemin
        else :
            print("Sans issue")

    def suivre(self, chemin: list[tuple[int, int]], pause: float = 0.2) -> None:
        """Joue le chemin pour de vrai, case par case, avec entrer_case() (les mêmes règles que le joueur),
        en affichant toute la carte à chaque pas (time.sleep(pause) pour avoir le temps de voir).
        S'arrête si le héros meurt ou atteint la sortie."""
        for destination in chemin:
            if entrer_case(self._heros, self._labyrinthe, destination):
                self._labyrinthe.afficher(destination)
                if self._heros.get_pv() <= 0 :
                    print("Game Over")
                    return
                print(self._heros)
                time.sleep(pause)
        print("Victoire")            

    # ---------------- Étape 6 : le chemin sûr ----------------

    def pertes_au_pire(self, symbole: str) -> int:
        """PV perdus par le guerrier contre ce monstre si le monstre frappe toujours au maximum.
        Le guerrier frappe en premier : il lui faut tours = math.ceil(pv_du_monstre / force) coups,
        donc le monstre riposte (tours - 1) fois, de (degats_max - armure) à chaque fois (jamais négatif).
        Exemple : contre un Dragon -> 35."""
        monstre = creer_monstre(symbole)
        tours = math.ceil(monstre.get_pv()/self._heros.get_force())-1
        dégats_subit = max(0,monstre.get_degats_max() - self._heros.get_armure())*tours
        return dégats_subit

    def pv_au_pire(self, chemin: list[tuple[int, int]]) -> int:
        """PV restants à la sortie si on suit ce chemin « au pire » :
        un monstre enlève ses pertes au pire, une potion rend 15 PV (sans dépasser le maximum).
        Retourne 0 si le guerrier meurt en route."""
        degats = 0
        for LC in chemin:
            if self._labyrinthe.get_case(LC[0],LC[1]) in BESTIAIRE :
                degats += self.pertes_au_pire(self._labyrinthe.get_case(LC[0],LC[1]))
        pv_restant = self._heros.get_pv() - degats
        return pv_restant
