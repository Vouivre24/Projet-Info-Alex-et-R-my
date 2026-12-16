"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien

print("avec Conan")
conan = Guerrier("Conan", 40, 6)
conan.subir_degats(5)
if conan.get_pv() != 37 :       # l'armure a absorbé 2 dégâts
    print("KO")
conan.subir_degats(1)
if conan.get_pv() != 37 :       # l'armure a tout absorbé 
    print("KO")
conan.subir_degats(100)
if conan.get_pv() != 0 :        # pas de PV négatifs
    print("KO")
if conan.attaquer() != 6 :
    print("KO")

print("avec Merlin")
merlin = Magicien("Merlin", 30, 12)
if merlin.attaquer() != 12:
    print("KO1")
if merlin.attaquer() != 2:     # plus assez de mana : coup de bâton
    print("KO2")
merlin.boire_potion()
if merlin.get_mana() != 12:
    print("KO3")

# À COMPLÉTER : des tests pour Archer, Monstre, Labyrinthe...
# consomme une flèche : touche (10 dégâts) avec une probabilité égale à sa dextérité, sinon 0 ; sans flèche : coup de dague (2 dégâts)
print("avec Robin")
robin = Archer("Robin", 40, 1.0, 1)   # dextérité 1.0 : il touche toujours (test déterministe)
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

# Jalon 2 : enlever les # devant les lignes suivantes
# print("Jalon 2")
# from labyrinthe import Labyrinthe
# from agent import Agent
# agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
# if agent.pertes_au_pire("D") != 35:
#     print("KO")
# sortie = agent.chercher_sortie(agent.construire_arbre())
# if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
#     print("KO")
# if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
#     print("KO")

print("Fin des tests. Se sont-ils tous bien passés ???")
