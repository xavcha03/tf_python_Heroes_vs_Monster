# Exercice récapitulatif : Heroes Vs Monsters

## Introduction

Bienvenue dans la forêt de « Shorewood », forêt enchantée du pays de « Stormwall ».

Dans cette forêt, se livre un combat acharné entre les héros d'une part et les monstres d'autre part.

Notre rôle est de donner vie à cette forêt au travers d'un programme écrit en console reprenant tous les concepts orientés objets vu au cours.

## Installation et utilisation

### Prérequis
- Python 3.7 ou supérieur
- pip (gestionnaire de paquets Python)

### Installation
1. **Cloner le projet** :
   ```bash
   git clone <url-du-repo>
   cd heroesVsMonster
   ```

2. **Installer les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

3. **Lancer le jeu** :
   ```bash
   python main.py
   ```

### Utilisation actuelle
Le jeu démarre avec :
- **3 Humains** et **3 Nains** dans l'équipe des héros
- **3 Loups**, **3 Orques** et **3 Dragonnets** dans l'équipe des monstres
- Un menu principal avec les options disponibles

### Options du menu
- **1. Afficher mon équipe** : Voir les statistiques de vos héros
- **2. Avancer** : *[À implémenter]* Exploration de la forêt
- **3. Inventaire** : *[À implémenter]* Gestion des ressources
- **4. Boutique** : *[À implémenter]* Achat et vente d'objets
- **5. Quitter** : Sortir du jeu

### Fonctionnalités disponibles
- ✅ **Système de personnages** : Création et affichage des héros et monstres
- ✅ **Système de combat** : Attaque et réception de dégâts
- ✅ **Interface utilisateur** : Affichage amélioré avec Rich
- ✅ **Gestion des équipes** : Organisation des personnages
- 🔄 **En développement** : Système de carte, événements, progression

## Univers du jeu

Décrivons, un peu ce monde, nous retrouvons deux familles de personnages, les héros : Humain ou nain et les monstres : Loup, Orque ou dragonnet.

## Caractéristiques des personnages

Chaque personnage possède différentes caractéristiques :
- **Endurance (End)**
- **Force (For)**
- **Points de vie (PV)**

### Calcul des caractéristiques

La force et l'endurance sont calculées à la création du personnage en lançant, pour chacune d'elles, quatre dé 6 faces et en n'en reprenant que les 3 meilleurs.

Les points de vie sont déterminés par l'endurance additionnée avec le modificateur¹ basé sur l'endurance.

## Système de combat

Les personnages ont une action **Frappe**. Lorsqu'un personnage frappe sur un autre, les dégâts sont déterminés par le jet d'un dé à 4 faces auquel on ajoute un modificateur¹ basé sur la caractéristique de Force. Une fois calculé, les dégâts sont retirés des points de vies de la cible.

## Système de butin

Les héros en tuant les monstres vont les dépouiller de leur richesse (Or et/ou Cuir)², qu'ils vont stocker sans limite.

Après chaque combat les héros se reposent et restaurent leurs points de vie et affronte le monstre suivant jusqu'à leur mort³.

## Types de personnages

### Héros

Nous avons deux types de héros :
- **Les humains** : qui ont +1 aux caractéristiques de Force et d'Endurance
- **Les nains** : qui ont plus 2 en Endurance

### Monstres

Ensuite nous avons les monstres :

#### Les loups :
- Ils peuvent être dépecés (donne du cuir)

#### Les orques :
- Ils ont +1 en force
- Ils ont de l'or

#### Les dragonnets :
- Ils ont +1 en endurance
- Ils ont de l'or
- Ils peuvent être dépecés (donne du cuir)

## Notes techniques

1. **Le modificateur** se base sur le score de la caractéristique pour ajouter un bonus ou un malus sur base des tests suivants : si la caractéristique est inférieure à 5 on ajoute -1, sinon si elle est inférieure à 10 alors on ajoute 0, sinon si elle est inférieure à 15 alors on ajoute +1, sinon on ajoute +2.

2. **L'or et le cuir** sont calculé à la création du monstre en sachant que l'or est calculé sur base d'un dé 6 faces tandis que le cuir est calculé sur base d'un dé 4 face.

3. **Mort des personnages** : Tout personnage meurt lorsque ses points de vies sont <= à 0.

4. **Aide au développement** : La classe « Random » devrait vous aider.



## Bonus Perso
- Affichage amélioré dans la console

## Extensions et Améliorations

### Système de carte matricielle

#### Concept de base
- **Carte 10x10** : Matrice représentant la forêt de Shorewood
- **Déplacement** : Mouvement case par case (haut/bas/gauche/droite)
- **Position du joueur** : Coordonnées X,Y avec historique des déplacements
- **Zones découvertes** : Système de mémorisation des zones explorées

#### Types de zones
- **Vide (0)** : Aucun événement, zone neutre
- **Forêt légère (1)** : Faible risque de combat, récolte de bois
- **Forêt dense (2)** : Risque moyen de combat, plus de ressources
- **Clairière (3)** : Zone de repos, événements positifs
- **Grotte (4)** : Monstres puissants, trésors rares
- **Ruines (5)** : Événements mystiques, artefacts anciens
- **Montagne (6)** : Ressources minérales, défis d'escalade
- **Rivière (7)** : Pêche, eau potable, événements aquatiques
- **Village (8)** : Marchands, repos, quêtes, sauvegarde
- **Sanctuaire (9)** : Amélioration permanente des héros

### Système d'événements aléatoires

#### Probabilités par zone
- **Forêt légère** : 30% Combat, 40% Récolte, 20% Découverte, 10% Rien
- **Forêt dense** : 50% Combat, 30% Récolte, 15% Découverte, 5% Rien
- **Clairière** : 10% Combat, 30% Repos, 40% Découverte, 20% Social
- **Grotte** : 70% Combat, 20% Trésor, 10% Événement mystique

#### Types d'événements
- **Combat** : Rencontres avec monstres selon la zone
- **Découverte** : Trésors, ressources, objets rares
- **Rencontre sociale** : Marchands, voyageurs, villageois
- **Événement mystique** : Autels, portails, visions prophétiques

### Système de ressources

#### Ressources par zone
- **Bois** : Forêt légère (1-2), Forêt dense (2-4)
- **Pierre** : Montagne (1-3), Ruines (1-2)
- **Eau** : Rivière (1-2), Clairière (1)
- **Herbes médicinales** : Clairière (1-2), Forêt dense (1)
- **Minerais** : Montagne (1-2), Grotte (1-3)

#### Utilisation des ressources
- **Crafting** : Création d'objets et d'équipements
- **Amélioration** : Boost temporaire ou permanent des stats
- **Téléportation** : Retour rapide vers zones connues
- **Commerce** : Échange avec les marchands

### Système de progression

#### Expérience et niveaux
- **Gain d'XP** : Après chaque combat et événement
- **Montée de niveau** : Amélioration automatique des caractéristiques
- **Compétences spéciales** : Nouvelles capacités par race
- **Équipements** : Armes, armures, objets magiques

#### Améliorations permanentes
- **Sanctuaire** : Boost permanent des stats de base
- **Entraînement** : Amélioration des capacités de combat
- **Connaissance** : Découverte de nouvelles zones et secrets

### Architecture modulaire

#### Structure des classes
- **Game** : Contrôleur principal, orchestration générale
- **Map** : Gestion de la matrice et des zones
- **Player** : Position, découvertes, état du joueur
- **EventManager** : Gestion des événements aléatoires
- **CombatManager** : Logique de combat avancée
- **ResourceManager** : Gestion des ressources et crafting
- **ProgressionManager** : Système d'XP et de niveaux

#### Organisation des dossiers
- **models/map/** : Classes liées à la carte et au déplacement
- **models/events/** : Gestion des événements et rencontres
- **models/managers/** : Gestionnaires spécialisés
- **models/ui/** : Interfaces utilisateur spécialisées

### Fonctionnalités avancées

#### Système de quêtes
- **Quêtes principales** : Objectifs liés à l'histoire
- **Quêtes secondaires** : Missions optionnelles pour récompenses
- **Quêtes d'exploration** : Découverte de zones cachées
- **Quêtes de collection** : Rassemblement d'objets rares

#### Événements spéciaux
- **Météo** : Influence sur les événements et les combats
- **Saisons** : Changement de disponibilité des ressources
- **Événements rares** : Fêtes, invasions, phénomènes magiques
- **Boss uniques** : Monstres légendaires dans des zones spécifiques

#### Système de retour
- **Marqueurs** : Points de téléportation personnalisés
- **Camps** : Installation de bases temporaires
- **Sentiers** : Création de chemins permanents
- **Village** : Point de sauvegarde et de repos

### Interface utilisateur enrichie

#### Affichage de la carte
- **Vue d'ensemble** : Matrice complète avec légende
- **Vue locale** : Zone 3x3 autour du joueur
- **Minimap** : Vue réduite en permanence
- **Légende** : Explication des symboles et zones

#### Menus spécialisés
- **Carte** : Navigation et exploration
- **Inventaire** : Gestion des ressources et objets
- **Statistiques** : Progression et caractéristiques
- **Journal** : Historique des événements et découvertes