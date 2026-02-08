# 1. LA BASE : On choisit l'image de départ
FROM python:3.9-slim

# 2. LE DOSSIER DE TRAVAIL : On crée un dossier /app dans l'ordinateur virtuel
# Toutes les commandes suivantes se feront à cet endroit
WORKDIR /app

# 3. LES OUTILS : On installe les bibliothèques Python nécessaires
# - pandas : pour nettoyer les CSV "sales"
# - sqlalchemy : pour faciliter la communication avec SQL
RUN pip install pandas sqlalchemy

# 4. LA COPIE : On copie tous les fichiers du dossier réel vers le conteneur
COPY . .

# 5. L'ORDRE FINAL : La commande qui se lance dès que le conteneur démarre
CMD ["python", "scripts/main.py"]