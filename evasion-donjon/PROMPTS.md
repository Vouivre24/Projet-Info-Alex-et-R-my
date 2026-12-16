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
  À partir du fichier monstre.py, donne-moi une explication sur le fonctionnement général des monstres à partir de la fiche séance, une structure générale du code (lignes et titres détaillés), ainsi que des lignes de code indispensables à la réussite du code et des tests, sans écrire le code test cette fois-ci. 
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

- **Gardé / rejeté** : Ce que j'ai accepté : la structure générale de la classe et les quelques fonctions proposées afin d'affiner cette structure ; Ce que j'ai refusé : j'ai refusé certains grands thèmes décrits dans la structure, car de manière similaire à l'entrée 1, ils ne reprenaient pas correctement, je trouve, le concept évoqué dans la fiche de consigne. Aussi, j'ai refusé le code exemple proposé automatiquement par Claude, car il ne me semblait trop complexe pour être compris par mon niveau de compétences en informatique. Aussi, je n'avais pas l'impression qu'il était complet par rapport à ce que demandait la fiche consigne. 
- **Vérifié** : J'ai vérifié le code général avec le code test que j'ai écrit, et ça fonctionne.
- **Appris** : J'ai approfondi ma compréhension de la structure générale attendue pour ce genre d'objets, et j'ai compris le détail et la décomposition de certaines fonctions qui me semblaient troubles. 
---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :
