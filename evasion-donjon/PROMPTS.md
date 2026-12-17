# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Rémy LEBOURG (A) - Alexandra SCHULZ (B)
Outil(s) d'IA utilisé(s) : (ex. Copilot, Claude, ChatGPT... dans VS Code ou dans le navigateur)
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : comment ? (ex. lu automatiquement par Copilot / copié en CLAUDE.md /
collé au début de chaque conversation ChatGPT)

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1 - 2026-12-11 - Aide pour définir Archer (auteur B)

- **Objectif** : Je voulais obtenir des explications sur les attendus et une structure générale de la classe, ainsi que des indications sur certaines lignes de code que je pourrais implémenter.
- **Prompt** :
  ```
  À partir du fichier archer.py, donne-moi une explication sur le fonctionnement du personnage, une structure générale du code (lignes et titres détaillés), ainsi que des lignes de code indispensables à la réussite du code et des tests. 
  ```
- **Résultat** : un contour général pour coder archer.py, et des références de cours (notamment sur l'encapsulation), mais aussi une clarification sur quelles fonctions il fallait éviter de mettre 2 fois (e.g. boire_potion car déjà inclus dans personnage.py), et un code complet pour les tests.
- **Gardé / rejeté** : Ce que j'ai accepté : le contour général + les conseils pour el code de archer.py que j'ai ensuite aussi appliqué à magicien.py ; Ce que j'ai refusé : j'ai refusé certains grands thèmes décrits dans la structure, car ils ne reprenaient pas correctement, je trouve, le concept évoqué dans la fiche de consigne. Aussi, j'ai refusé le code test proposé automatiquement par Claude, car (1) il n'était pas homogène avec ce qu'avait fait Rémy, et (2) il ne correspondait pas aux tests évoqué dans la fiche séance. 
- **Vérifié** : J'ai vérifié le code général avec la structure de Claude via le code test que j'ai écrit, et le code que j'ai écrit selon les grandes lignes de Claude fonctionne
- **Appris** : J'ai approfondi ma compréhension des encapsulations, et des super.__init, ainsi que la structure générale d'un personnage avec les différentes fonctions, que j'ai pu appliquer dans la classe magicien. 

---

## Entrée 2 - 2026-12-16 - Aide pour définir les monstres (auteur B)

- **Objectif** : Je souhaitais clarifier les objectifs et obtenir une architecture générale de à quoi doit ressembler la classe Monstre.
- **Prompt** :
  ```
  À partir du fichier monstre.py, donne-moi une explication sur le fonctionnement général des monstres à partir de la fiche séance, une structure générale du code (lignes et titres détaillés), ainsi que des lignes de code indispensables à la réussite du code et des tests, sans écrire le code test cette fois-ci. 
  ```
- **Résultat** : un contour général pour code monstre.py, mais aussi une clarification sur quelles fonctions détaillées précisément, et un "guideline" pour le code tests.
- **Gardé / rejeté** : Ce que j'ai accepté : la structure générale de la classe et les quelques fonctions proposées afin d'affiner cette structure ; Ce que j'ai refusé : j'ai refusé certains grands thèmes décrits dans la structure, car de manière similaire à l'entrée 1, ils ne reprenaient pas correctement, je trouve, le concept évoqué dans la fiche de consigne. Aussi, j'ai refusé le code exemple proposé automatiquement par Claude, car il ne me semblait trop complexe pour être compris par mon niveau de compétences en informatique. Aussi, je n'avais pas l'impression qu'il était complet par rapport à ce que demandait la fiche consigne. 
- **Vérifié** : J'ai vérifié le code général avec le code test que j'ai écrit, et ça fonctionne.
- **Appris** : J'ai approfondi ma compréhension de la structure générale attendue pour ce genre d'objets, et j'ai compris le détail et la décomposition de certaines fonctions qui me semblaient troubles.

---
## Entrée 3 - 2026-12-16 - Aide pour définir la structure de jeu.py (auteur B)

- **Objectif** : J'ai écrit un prompt Claude ayant pour but de clarifier la structure de la fonction def combat() dans le jeu.py (règles).
- **Prompt** :
  ```
  À partir du fichier jeu.py, détailler, comme pour monstre.py et archer.py la structure générale et les grandes lignes pour coder la fonction "def combat()". J'ai besoin de : comprendre les étapes différentes, les fonctions importantes à inclure absolument, et ce que doit faire chaque partie, ce que chaque partie porte comme conséquences.
  ```
- **Résultat** : Exemple (une partie de ce que Claude a produit comme réponse au prompt) : # 2. Tant que le héros ET le monstre sont vivants :
        a) le héros frappe :
           - degats = heros.attaquer()
           - monstre.subir_degats(degats)
           - afficher "Conan inflige 6 dégâts -> Gobelin (4/10 PV)"
           - si le monstre est mort : afficher " mort !" et sortir de la boucle
        b) le monstre riposte (seulement s'il est encore vivant) :
          - noter les PV du héros AVANT
          - degats = monstre.attaquer()
          - heros.subir_degats(degats)
          - calculer pv_perdus = PV avant - PV après
          - si heros est un Guerrier (isinstance) : afficher le détail
            "... inflige 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> ..."
           sinon : afficher "... inflige 3 dégâts -> ..."

- **Gardé / rejeté** : Ce que j'ai accepté : la structure générale de la classe et les quelques fonctions proposées afin d'affiner cette structure ; Ce que j'ai refusé : je n'ai rien refusé de particulier dans cette partie, car Claude ne m'a pas donné de code à proprement parler, mais j'ai essayé de faire varier les titres en ayant une meilleure compréhension de la fiche consigne.
- **Vérifié** : Aucune vérification nécessaire pour cette étape, j'ai simplement écrit le code, et ça a fonctionné avec les tests de la fin du Jalon 1. 
- **Appris** : J'ai approfondi ma compréhension de la structure générale attendue pour la fonction, et en ayant cette structure en tête, j'ai réussi à décomposer de manière similaire les différentes situations / différents cas me permettant d'obtenir main.py, qui est très itérative (suite logique de questions "if").
---

## Entrée 4 - 2026-12-17 - Correction de agent.py pour le chemin sûr (auteur B)

* Objectif :  `agent.py` ne fonctionnait pas pour l'étape 6 (chemin sûr, choix 4 du menu). Je voulais comprendre pourquoi et obtenir une correction.
* Prompt : `aide-moi à corriger ce code par rapport à cette fiche consigne, je ne sais pas d'où vient l'erreur.`
* Résultat : L'IA a listé les bugs de mon code, puis a fourni un `agent.py` corrigé en entier. Bugs signalés :
  1. `pv_au_pire` ignorait les potions et retournait un nombre négatif quand le guerrier meurt, au lieu de 0 : le
     test `pv_au_pire(chemin) == 0` du menu 4 ne se déclenchait donc jamais et l'agent suivait le chemin mortel.
  2. `plus_court_chemin` et `construire_arbre` n'avaient pas le paramètre `a_eviter`.
  3. `plus_court_chemin` lisait `get_parent()` avant de vérifier que la sortie existait (`AttributeError`), et
     retournait `None` au lieu de `[]` quand il n'y avait pas de chemin.
  4. `chercher_sortie` faisait un `pop(0)` sur une file vide (`IndexError`) si la sortie était inaccessible.
  5. `suivre` testait la mort du héros seulement quand `entrer_case` retournait `True` : après un combat perdu,
     il continuait et affichait « Victoire ».
  6. Le nom de la méthode `voisin` ne correspondait pas à `voisins` du sujet.
  `pertes_au_pire` était correcte (Dragon : 5 ripostes × 7 = 35).
* Gardé / rejeté : Ce que j'ai repris tel quel, ce que j'ai réécrit moi-même, et pourquoi ; l'IA a supposé l'existence de `get_pv_max()` dans `Personnage`.
* Vérifié : Choix 3 sur le niveau 2, l'agent doit mourir ; choix 4, l'agent doit afficher « Trop dangereux ! » puis s'échapper ; `plus_court_chemin` sur un niveau sans sortie doit retourner `[]`. L'IA n'a exécuté aucun code : la vérification est à faire de mon côté.
* Appris : Pourquoi `pv_au_pire` doit parcourir le chemin dans l'ordre (une potion avant un dragon peut sauver le guerrier, pas après), pourquoi on retire le départ et la sortie de `a_eviter` (`chemin[1:-1]`), la seule condition à ajouter dans `construire_arbre`.

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
  - Une structure de départ pour `archer.py`, `monstre.py` et `combat()` (étapes, méthodes à ne pas redéfinir,
    liens avec le cours : encapsulation, `super().__init__`, polymorphisme), que nous avons ensuite
    appliquée nous-mêmes, par exemple à `magicien.py` et à `main.py`.
  - Des explications ligne par ligne quand nous ne comprenions pas (dextérité et `random.random()`,
    `isinstance`, `min()` pour l'armure, dépaquetage de `DIRECTIONS[touche]`, fonction `choisir`).

- Ce qu'elle a mal fait / ce qu'on a dû corriger :
  - Dans la structure de `combat()`, l'IA proposait de calculer les PV perdus par « PV avant moins PV après ».
    C'est faux quand le héros meurt, car les PV sont plafonnés à 0 : le nombre de dégâts bloqués affiché
    serait trop grand. Corrigé avec `bloques = min(degats, heros.get_armure())`.
  - L'IA a fait des hypothèses sur `personnage.py` (noms des getters, signature de `__init__`) sans l'avoir
    lu : nous avons dû vérifier chaque nom dans notre code.
  - Nos propres erreurs, trouvées en relisant : test du magicien avec 12 de mana (deux boules de feu possibles,
    donc `KO2` à tort) et `is not` à la place d'un `not` dans le test du gobelin.
  - Certaines propositions ont été refusées : thèmes de structure qui ne suivaient pas le sujet, et code de test
    non homogène avec celui du binôme.

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
  - Une relecture de notre `agent.py` qui ne fonctionnait pas pour le chemin sûr : elle a repéré les causes une
    par une au lieu de nous laisser chercher.
  - Une explication de pourquoi l'agent suivait le chemin mortel du niveau 2 : `pv_au_pire` retournait un nombre
    négatif au lieu de 0, donc le test `pv_au_pire(chemin) == 0` ne se déclenchait jamais.
  - Une proposition pour `main.py` (fonction qui cherche un autre chemin en ajoutant les cases du chemin refusé à
    `a_eviter`).

- Ce qu'elle a mal fait / ce qu'on a dû corriger :
  - Le code n'a pas été exécuté par l'IA : il a fallu le tester nous-mêmes sur le niveau 2 (choix 3 puis 4).
  - Elle a supposé des noms (`get_pv_max()`, `voisins`) qui doivent correspondre à notre code.
  - Bugs de notre `agent.py` corrigés : paramètre `a_eviter` manquant, plantage de `chercher_sortie` et de
    `plus_court_chemin` quand la sortie n'est pas dans l'arbre, potions ignorées dans `pv_au_pire`, et `suivre()`
    qui continuait et affichait « Victoire » alors que le héros était mort.
  - À confirmer après nos tests : le choix 3 meurt bien sur le niveau 2 et le choix 4 s'échappe.
