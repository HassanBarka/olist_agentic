import kagglehub
import shutil
from pathlib import Path

# Dossier de destination
destination = Path("./data/raw")
destination.mkdir(parents=True, exist_ok=True)

# Télécharger le dataset depuis Kaggle
path = kagglehub.dataset_download("olistbr/brazilian-ecommerce")

# Copier les fichiers dans data/raw
for file in Path(path).iterdir():
    if file.is_file():
        shutil.copy2(file, destination / file.name)

print("Dataset téléchargé avec succès !")
print("Emplacement :", destination.resolve())

# Afficher les fichiers téléchargés
for file in destination.iterdir():
    print(file.name)