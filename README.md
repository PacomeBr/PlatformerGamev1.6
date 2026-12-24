# Alien-Bit

Un jeu de plateforme 2D développé en Python avec la bibliothèque **Pygame**.

![Screenshot du jeu](assets/screenshot.png) *(Optionnel : ajoute une capture d'écran de ton jeu et adapte le chemin)*

## Fonctionnalités

- Système de niveaux avec chargement dynamique de cartes (*tilemaps*)
- Gestion des collisions (blocs solides et objets)
- Déplacements fluides et système de saut avec gravité

## Contrôles

| Touche | Action |
| :--- | :--- |
| `Flèches` / `Q` `D` | Se déplacer à gauche / droite |
| `S` | Utiliser (Objet / Porte) |
| `Espace` / `Z` / `Flèche haut` | Sauter / Escalader|


## Lancer le jeu

### Option 1 : Version exécutable (Windows) — *Sans installation*
1. Télécharge la dernière version depuis l'onglet **[Releases](../../releases)**.
2. Extrais le fichier `.zip`.
3. Double-clique sur `Alien-Bit.exe`  (`PlatformerGamev1.6\dist\Alien-Bit`) pour jouer.


### Option 2 : Lancer depuis le code source

**Prérequis :** Python 3.10+ et Pygame.

1. Clone le dépôt :
   ```bash
   git clone https://github.com/PacomeBr/PlatformerGamev1.6.git
   cd PlatformerGamev1.6
