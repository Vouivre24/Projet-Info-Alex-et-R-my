import os
from colorama import Back, Fore, Style, just_fix_windows_console

just_fix_windows_console()   # pour que les couleurs marchent dans le terminal Windows

chemin_fichier = chemin_fichier = os.path.join(os.path.dirname(os.path.abspath(__file__)), "niveaux/niveau1.txt")

# Les symboles de la carte
MUR = "#"
VIDE = "."
DEPART = "H"
SORTIE = "S"
POTION = "P"
PERSONNAGE = "@"
DRAGON = "D"
SQUELETTE = "K"
GOBELIN = "G"
FOG = "F"
COFFRE = "C"
CLE = "L"
OR = "O"

# touche -> (nom de la direction, déplacement en ligne, déplacement en colonne)
DIRECTIONS: dict[str, tuple[str, int, int]] = {
    "z": ("nord", -1, 0),
    "s": ("sud", 1, 0),
    "q": ("ouest", 0, -1),
    "d": ("est", 0, 1),
}   

# Objets du jeu -> nom lié au nombre, si utilistable hors évennement, nom
OBJETS: dict[str, list[int,bool]] = {
    "P":[1,True,"Potion"],#potion
    "L":[1,False,"Clé"],#clé
    "O":[10,False,"Or"],#or
}

BESTIAIRE: dict[str, tuple[str, int, int, int]] = {
    "G": ("Gobelin", 10, 1, 4),
    "K": ("Squelette", 15, 2, 6),
    "D": ("Dragon", 35, 4, 9),
}

class Labyrinthe:
    """Une grille de caractères lue dans un fichier texte (voir le dossier niveaux/).
    Une position est un tuple (ligne, colonne) ; la case en haut à gauche est (0, 0)."""

    def __init__(self, chemin_fichier: str,lumière: bool) -> None:
        # chemin pris depuis le dossier de ce fichier : marche même si Python est lancé ailleurs
        chemin_fichier = os.path.join(os.path.dirname(os.path.abspath(__file__)), chemin_fichier)
        self._grille: list[list[str]] = []
        self.grilleFog: list[list[str]] = []
        with open(chemin_fichier, encoding="utf-8") as fichier:
            for ligne in fichier:
                if ligne.strip() != "":                          # on ignore les lignes vides
                    self._grille.append(list(ligne.rstrip("\n")))  # une ligne = une liste de caractères
                    self.grilleFog.append(list(("F"*len(ligne)).rstrip("\n")))
        self._depart: tuple[int, int] = (0, 0)        
        for l in range(len(self._grille)):
            for c in range(len(self._grille[l])):
                if self._grille[l][c] == DEPART:
                    self._depart = (l,c)
                    self._grille[l][c] = DEPART
                    self.grilleFog[l][c] = DEPART
        self._lumière: bool = lumière
        self.voisin_position : list = []

    def get_depart(self) -> tuple[int, int]:
        return self._depart

    def get_case(self, l: int, c: int) -> str:
        """Le contenu de la case (l, c). En dehors de la grille : on fait comme si c'était un mur."""
        return self._grille[l][c]

    def vider_case(self, l: int, c: int) -> None:
        """La case devient un couloir (monstre vaincu, potion bue)."""
        self._grille[l][c] = VIDE
        pass

    def decrire(self, position: tuple[int, int]) -> None:
        self.voisin_position = []
        """Vue du héros, qui ne voit que immédiatement autour de sa case. Exemple d'affichage :
        Les passages possibles sont : nord, sud."""
        string = "Les passages possibles sont :\n"
        for NSOE in DIRECTIONS :
            case = self.get_case(position[0] + DIRECTIONS[NSOE][1], position[1] + DIRECTIONS[NSOE][2])
            if case != MUR :
                string += DIRECTIONS[NSOE][0]+" :"
                if case in BESTIAIRE :
                    string += " " + BESTIAIRE[case]
                elif case in OBJETS :
                    string += " " + OBJETS[case]
                else:
                    string += " juste un couloir"
                string += ".\n"
        print(string)

    def voisin(self, position : tuple[int,int]) -> list[tuple[int, int]] :
        self.voisin_position = []
        if self.get_case(position[0]-1,position[1]) != MUR: #Nord
            self.voisin_position.append((position[0]-1,position[1]))
        if self.get_case(position[0],position[1]+1) != MUR: #Est
            self.voisin_position.append((position[0],position[1]+1))       
        if self.get_case(position[0]+1,position[1]) != MUR: #Sud
            self.voisin_position.append((position[0]+1,position[1]))
        if self.get_case(position[0],position[1]-1) != MUR: #Ouest
            self.voisin_position.append((position[0],position[1]-1))
        return self.voisin_position #liste de tuple

    def updateFog(self,position: tuple[int,int]):
        for Orientation in DIRECTIONS:
            self.grilleFog[position[0] + DIRECTIONS[Orientation][1]][position[1] + DIRECTIONS[Orientation][2]] = self.get_case(position[0] + DIRECTIONS[Orientation][1],position[1] + DIRECTIONS[Orientation][2])

    
    def afficher(self, position_heros: tuple[int, int]) -> None:
        """Vue du héros, en mode lumière : affichage de toute la carte, en couleur (héros @ en vert, monstres en rouge...)."""
        # À COMPLÉTER. Exemple d'utilisation de colorama :
        #     print(Fore.RED + "G" + Style.RESET_ALL)       # G en rouge, puis retour à la normale
        # Astuce : construire chaque ligne dans une chaîne de caractères (str), puis l'afficher avec print.
        # Parcours du labyrinthe, pour affichage des cases
        if self._lumière == False :
            self.updateFog(position_heros)
            grille = self.grilleFog
        else :
            grille = self._grille
        a = 0
        Case = self.get_case(position_heros[0],position_heros[1])
        self._grille[position_heros[0]][position_heros[1]] = PERSONNAGE
        self.grilleFog[position_heros[0]][position_heros[1]] = PERSONNAGE
        for L in grille:
            print(a, end=" ")
            for i in L:
                if i[0] == VIDE:
                    print(Fore.WHITE + VIDE + Style.RESET_ALL, end="")
                elif i[0] == MUR:
                    print("\033[1;38;2;181;181;181;48;2;153;0;0m" + MUR + Style.RESET_ALL, end="") #Mur en gris code couleur ANSI
                elif i[0] == DEPART:
                    print("\033[1;38;2;255;149;0m" + DEPART + Style.RESET_ALL, end="")
                elif i[0] == SORTIE :
                    print(Fore.BLUE + SORTIE + Style.RESET_ALL, end="")
                elif i[0] == POTION :
                    print(Fore.RED + POTION + Style.RESET_ALL, end="")
                elif i[0] == DRAGON :
                    print(Fore.GREEN + DRAGON + Style.RESET_ALL, end="")
                elif i[0] == SQUELETTE :
                    print(Fore.YELLOW + SQUELETTE + Style.RESET_ALL, end="")
                elif i[0] == GOBELIN :
                    print(Fore.LIGHTGREEN_EX + GOBELIN + Style.RESET_ALL, end="")
                elif i[0] == PERSONNAGE :
                    print(Fore.LIGHTBLUE_EX + PERSONNAGE + Style.RESET_ALL, end="")
                elif i[0] == FOG :
                    print("\033[1;30;48;2;148;148;148m" + "3" + Style.RESET_ALL, end="")
                elif i[0] == COFFRE :
                    print("\033[1;93;48;2;153;82;0m" + COFFRE + Style.RESET_ALL, end="")
                else:
                    print(Back.MAGENTA + Fore.BLACK + "?" + Style.RESET_ALL, end="")
            a += 1
            print("")
        self._grille[position_heros[0]][position_heros[1]] = Case
        self.grilleFog[position_heros[0]][position_heros[1]] = Case

#pour faire des tests
if __name__ == "__main__":
    labyrinthe = Labyrinthe("niveaux/niveau1.txt",True)
    labyrinthe.afficher(labyrinthe.get_depart())


    # ---------------- Jalon 2 ----------------

    def voisins(self, position: tuple[int, int]) -> list[tuple[int, int]]:
        """Les cases voisines (nord, sud, ouest, est) qui ne sont pas des murs."""
        # À COMPLÉTER au jalon 2
        pass
