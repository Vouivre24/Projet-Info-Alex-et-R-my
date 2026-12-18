# Projet-Info-Alex-et-Remy
Evasion d'un donjon

## Pourcentage d'implication ##
- Rémy LEBOURG :
- Alexandra SCHULZ : 

## Lancement ##

Depuis le dossier racine du projet (les cartes sont lues avec le chemin niveaux/...) :

`python main.py`

Pour lancer les tests :

`python tests.py`

Aucune ligne KO ne doit s'afficher.

## Comment jouer ##

Au lancement, un menu propose :

Jouer (mode normal : on ne voit que les directions où il n'y a pas de mur)
Jouer en mode lumière (toute la carte est affichée, le héros est le @ bleu clair)
Agent : plus court chemin <!-- jalon 2 -->
Agent : chemin sûr <!-- jalon 2 -->

Puis on choisit le niveau (1 ou 2), le type de héros et son nom.

### Héros	Particularité ###
Guerrier	son armure réduit les dégâts subis
Archer	tire des flèches (touche avec une probabilité égale à sa dextérité), coup de dague sans flèche
Magicien	boule de feu qui coûte du mana, coup de bâton sans mana

Déplacements : z nord, q ouest, s sud, d est, x quitter.

Légende de la carte : # mur, . couloir, S sortie, P potion (rend 15 PV), G gobelin, K squelette, D dragon.

Le jeu se termine par VICTOIRE ! en atteignant la sortie, ou GAME OVER si les PV tombent à 0.

## Organisation du projet ##
evasion-donjon/
├── main.py          point d'entrée : menu et boucle de jeu
├── personnage.py    classe abstraite Personnage
├── guerrier.py      classe Guerrier
├── archer.py        classe Archer
├── magicien.py      classe Magicien
├── monstre.py       classe Monstre et creer_monstre()
├── labyrinthe.py    classe Labyrinthe (lecture de la carte, affichage)
├── jeu.py           règles : combat() et entrer_case()
├── noeud.py         classe Noeud : arbre des chemins (jalon 2)
├── agent.py         classe Agent (jalon 2)
├── tests.py         tests
├── niveaux/         cartes des niveaux (niveau1.txt, niveau2.txt)
├── requirements.txt bibliothèques nécessaires
├── PROMPTS.md       journal d'utilisation de l'IA
└── AGENTS.md        instructions données à l'IA

## Utilisation de l'IA ##

L'usage de l'IA est tracé dans PROMPTS.md.
