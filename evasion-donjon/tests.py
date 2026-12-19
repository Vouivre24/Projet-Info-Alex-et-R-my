"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer
import monstre
from labyrinthe import OBJETS

# GUERRIER
print("avec Conan")
conan = Guerrier("Conan", 40, 6, {})
conan.subir_degats(5)
if conan.get_pv() != 37 :       # l'armure a absorbé 2 dégâts
    print("KO1")
conan.subir_degats(1)
if conan.get_pv() != 37 :       # l'armure a tout absorbé 
    print("KO2")
conan.subir_degats(100)
if conan.get_pv() != 0 :        # pas de PV négatifs
    print("KO3")
if conan.attaquer() != 6 :
    print("KO4")
if conan.__str__() != "Conan (0/40) [6 force]" :
    print("KO5")


# MAGICIEN
print("avec Merlin")
merlin = Magicien("Merlin", 30, 12, {})
if merlin.attaquer() != 12:
    print("KO1")
if merlin.attaquer() != 2:     # plus assez de mana : coup de bâton
    print("KO2")
merlin.boire_potion()
if merlin.get_mana() != 12:
    print("KO3")

# À COMPLÉTER : des tests pour Archer, Monstre, Labyrinthe...
# ARCHER
print("avec Robin")
robin = Archer("Robin", 40, 1.0, 1, {})   # dextérité 1.0 : il touche toujours (test déterministe)
if robin.attaquer() != 10:
    print("KO1")
if robin.get_fleches() != 0:          # la flèche a été consommée
    print("KO2")
if robin.attaquer() != 2:             # plus de flèche : coup de dague
    print("KO3")
robin.subir_degats(20)
robin.boire_potion()
if robin.get_pv() != 35:              # 40 - 20 + 15
    print("KO4")
if robin.get_fleches() != 0:          # la potion ne rend pas de flèches
    print("KO5")


# MONSTRES
gobelin = monstre.creer_monstre("G")
if gobelin.get_pv() != 10 or gobelin.get_degats_max() != 4:
    print("KO1 gobelin")
for i in range(100):
    atq = gobelin.attaquer()
    if i is not 1 and (1 <= atq <= 4):
        print(i,"KO2 attaque gobelin",atq)

squelette = monstre.creer_monstre("K")
if squelette.get_pv() != 15 or squelette.get_degats_max() != 6:
    print("KO1 squelette")
for i in range(100):
    if i is not 2 and 2 <= squelette.attaquer() <= 6:
        print("KO2 attaque squelette")

dragon = monstre.creer_monstre("D")
if dragon.get_pv() !=35 or dragon.get_degats_max() != 9:
    print("KO1 dragon")
for _ in range(100):
    if i is not 4 and 4 <= gobelin.attaquer() <= 9:
        print("KO2 attaque dragon")

# Jalon 2 : enlever les # devant les lignes suivantes
print("Jalon 2")
from labyrinthe import Labyrinthe
from agent import Agent
inventaire = {}
agent = Agent(Guerrier("Agent", 40, 6,inventaire), Labyrinthe("niveaux/niveau2.txt", True))
if agent.pertes_au_pire("D") != 35:
    print(agent.pertes_au_pire("D"))
    print("KO1")
sortie = agent.chercher_sortie(agent.construire_arbre())
if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
    print("pronfondeur",sortie.profondeur())
    print("KO2")
if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
    print("KO3")

# Jalon Bonus : Have fun
print("Jalon Bonus")
print(agent._heros.voir_inventaire())
agent._heros.ajouter_item("O",[2,False,"Or"])
if "O" not in agent._heros.voir_inventaire():
    print("Inventaire KO1")
agent._heros.extraire_item("O",1)
if agent._heros.voir_inventaire() != {"O":[1,False,"Or"]}:
    print("Inventaire KO2")
agent._heros.ajouter_item("O",[10,False,"Or"])
if agent._heros.voir_inventaire() != {"O":[11,False,"Or"]}:
    print("Inventaire KO2")
print("Fin des tests. Se sont-ils tous bien passés ???")