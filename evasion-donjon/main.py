"""L'Évasion du Donjon - point d'entrée du jeu : python main.py"""
from personnage import Personnage
from guerrier import Guerrier
from archer import Archer
from magicien import Magicien
from labyrinthe import Labyrinthe, DIRECTIONS, SORTIE, OBJETS
from jeu import entrer_case, entrer_case_bis
from agent import Agent


def choisir(question: str, reponses: list[str]) -> str:
    """Pose la question jusqu'à obtenir une des réponses autorisées (fourni)."""
    choix = ""
    while choix not in reponses:
        choix = input(question).strip().lower()
    return choix


def choisir_heros() -> Personnage:
    """Demande la classe et le nom du héros, et le crée.
    Héros conseillés : Guerrier(nom, 40, 6), Archer(nom, 40, 0.85, 15), Magicien(nom, 30, 40)."""
    choix = choisir("Votre héros : 1. Guerrier   2. Archer   3. Magicien\n> ", ["1", "2", "3"]) #affiche le choix possible des héros
    nom = input("Son nom : ").strip() #interaction utilisateur : nom du héros
    # déclinaison des choix / processus logique : si 1 on associe à ..., ou si 2 on associe à ..., sinon ...
    if choix == "1":
        return Guerrier(nom, 40, 6, {})
    if choix == "2":
        return Archer(nom, 40, 0.85, 15, {})
    return Magicien(nom, 30, 40,{})


def jouer(heros: Personnage, labyrinthe: Labyrinthe, lumiere: str) -> None:
    """Jalon 1 : la boucle de jeu, le joueur se déplace à la main.
    Tant que le héros est vivant :
      - afficher la vue du héros (labyrinthe.decrire) ou, en mode lumiere, toute la carte (labyrinthe.afficher),
        puis le héros (print(heros)) ;
      - lire une touche : choisir("Déplacement (z/q/s/d), x pour quitter : ", list(DIRECTIONS) + ["x"]) ;
      - calculer la case de destination grâce à DIRECTIONS, puis appeler entrer_case() ;
      - si le héros est entré : il change de position ; si c'est la SORTIE -> VICTOIRE !
    Si le héros meurt : GAME OVER."""
    position = labyrinthe.get_depart()
    while heros.get_pv() > 0:
        # 1. La vue
        if lumiere == "2":
            labyrinthe.afficher(position)
        if lumiere == "5":
            labyrinthe.afficher(position)
        else:
            labyrinthe.decrire(position)
        print(heros)

        # 2. La touche pour le déplacement
        touche = choisir("Déplacement (z/q/s/d), x pour quitter, i pour voir l'inventaire et u pour utiliser un objet: ", list(DIRECTIONS) + ["x"] + ["i"] + ["u"])
        if touche == "x":
            print("Vous quittez le donjon.")
            return

        if touche == "i":
            print("Votre inventaire :")
            heros.voir_inventaire()

        if touche == "u":
            inventaire: list[str] = list(heros.inventaire)
            max_inv = len(heros.inventaire)
            heros.voir_inventaire()
            print(f"{max_inv+1}. Sortir")
            touche2: int = int(choisir("",[f"{x+1}" for x in range(max_inv+1)]))-1
            print(touche2)
            if touche2 == max_inv :
                print("Pas d'utilisation")
            elif OBJETS[inventaire[touche2-1]][1] == True:
                print("Vous utilisez", OBJETS[inventaire[touche2]][2])
                entrer_case_bis(heros, inventaire[touche2])
                heros.extraire_item("P",1)
            elif OBJETS[inventaire[touche2]][1] == False:
                print("Objet inutilisable.")


        # 3. La destination
        if touche in list(DIRECTIONS.keys()):
            nom, d_ligne, d_colonne = DIRECTIONS[touche]
            print(DIRECTIONS[touche],position[0])
            destination = (position[0] + d_ligne, position[1] + d_colonne)

            # 4. Les règles
            if entrer_case(heros, labyrinthe, destination):
                position = destination # déinfir la position du personnage
                if labyrinthe.get_case(position[0], position[1]) == SORTIE: # get_case retourne le caractère de la case : "#", ".", "P", "S", etc.
                    print("VICTOIRE !")
                    return

    print("GAME OVER")


def main() -> None:
    print("=== L'Évasion du Donjon ===")
    mode = choisir(
        "1. Jouer\n2. Jouer (mode lumière)\n3. Agent : plus court chemin\n4. Agent : chemin sûr\n5. Jouer (Fog of war)\n> ",
        ["1", "2", "3", "4", "5"],
    )
    niveau = choisir("Niveau 1 ou 2 ? ", ["1", "2"])
    if mode == "5":
        if niveau == "1":
            labyrinthe = Labyrinthe("niveaux/niveau1.txt",False)
        else:
            labyrinthe = Labyrinthe("niveaux/niveau2.txt",False)
    else :
        if niveau == "1":
            labyrinthe = Labyrinthe("niveaux/niveau1.txt",True)
        else:
            labyrinthe = Labyrinthe("niveaux/niveau2.txt",True)

    # JALON 2
    if mode in ("1", "2", "5"):
        jouer(choisir_heros(), labyrinthe, mode)
    elif mode == "3": 
        agent = Agent(Guerrier("Agent", 40, 6, {}), labyrinthe)
        agent.suivre(agent.plus_court_chemin())
    else:
        agent = Agent(Guerrier("Agent", 40, 6, {}), labyrinthe)
        agent.suivre(agent.plus_sûr_chemin())


if __name__ == "__main__":
    main()
