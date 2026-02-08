Pipeline ETL : Gestion de Flotte de Vélos

Ce projet implémente une solution automatisée pour l'intégration et le nettoyage des données relatives à une flotte de vélos en libre-service. L'objectif est de transformer des fichiers sources bruts en une base de données structurée et prête à l'analyse.

Objectif du Projet:
Développer un pipeline robuste capable de gérer la flotte et les trajets de vélos en automatisant les étapes d'Extraction, de Transformation et de Chargement (ETL).

 Stack Technique:
Docker & Docker-Compose: Isolation de l'environnement et reproductibilité totale.
Python (Pandas): Moteur de traitement de données.
SQLite: Stockage relationnel local pour une gestion agile.

Architecture des Fichiers:
 `/data` : Stockage des fichiers CSV locaux (stations et trajets).
 `/scripts` : Logique de traitement Python (`main.py`).
 `/database` : Base de données générée `velos.db`.
 `docker-compose.yml` : Orchestration du service et gestion des volumes persistants.

 Défis Techniques & Résolution :
Le défi majeur de ce projet a été la qualité des données sources. J'ai mis en place un Pipeline de nettoyage intelligent pour résoudre les problèmes suivants :
Erreur d'encodage `0xff` : Gestion spécifique du format UTF-16 généré par certains systèmes Windows.

Caractères invisibles (BOM) : Suppression automatisée du marqueur `ï»¿` en début de fichier qui empêchait la lecture correcte des colonnes.

Multi-encodage: Le script teste dynamiquement plusieurs types d'encodage pour garantir la continuité du service même si le format source change.

Lancement Rapide:
S'assurer que Docker Desktop est actif, puis exécutez :
```bash
docker-compose up --build