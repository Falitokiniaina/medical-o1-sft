# 🚀 Guide de Démarrage Rapide - Google Colab

## 📝 Instructions Étape par Étape

### 1️⃣ Préparer votre environnement

1. **Ouvrir Google Colab**: Allez sur https://colab.research.google.com/
2. **Créer un nouveau notebook**: Fichier → Nouveau notebook
3. **Activer le GPU**: 
   - Cliquez sur "Runtime" → "Change runtime type"
   - Sélectionnez "GPU" (T4)
   - Cliquez sur "Save"

### 2️⃣ Installation (Première cellule)

```python
# Installation des dépendances
!pip install -q transformers datasets peft trl bitsandbytes accelerate sentencepiece pyyaml

# Télécharger et extraire le projet
!gdown --folder "VOTRE_LIEN_GOOGLE_DRIVE" # OU uploader les fichiers
# OU cloner depuis GitHub si vous avez mis le projet là

# Se déplacer dans le dossier
%cd medical-sft-project

# Vérifier l'installation
import torch
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA disponible: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
```

### 3️⃣ Monter Google Drive (Deuxième cellule)

```python
from google.colab import drive
drive.mount('/content/drive')

# Vérifier que Drive est monté
import os
print("Drive monté:", os.path.exists('/content/drive/MyDrive'))
```

### 4️⃣ Lancer l'entraînement (Troisième cellule)

```python
# Lancer le script d'entraînement
!python scripts/04_train_model.py
```

⏱️ **Durée estimée**: 10-12 heures pour 1 epoch sur Qwen2.5-1.5B avec Colab gratuit

### 5️⃣ Tester le modèle (Après entraînement)

```python
# Tester le modèle entraîné
!python scripts/06_inference.py
```

---

## 🔧 Commandes Rapides pour Colab

### Vérifier l'état du GPU
```python
!nvidia-smi
```

### Vérifier l'espace disque
```python
!df -h
```

### Voir les fichiers
```python
!ls -lh
```

### Nettoyer la mémoire GPU
```python
import torch
import gc

torch.cuda.empty_cache()
gc.collect()
```

### Surveiller l'entraînement
```python
# Voir les logs en temps réel
!tail -f /content/drive/MyDrive/medical-sft/logs/training_log.txt
```

---

## 💡 Astuces pour Colab Gratuit

### 1. Éviter les déconnexions
- Garder l'onglet ouvert
- Installer l'extension "Colab Auto-Refresh"
- Exécuter occasionnellement une cellule vide

### 2. Économiser la mémoire
Si vous avez des erreurs "Out of Memory":

```python
# Dans config.yaml, réduire ces valeurs:
# max_seq_length: 512  # au lieu de 1024
# lora_r: 8            # au lieu de 16
```

### 3. Tester rapidement
Pour tester le code rapidement avant le long entraînement:

```python
# Dans config.yaml, ajouter:
# max_samples: 1000  # Utiliser seulement 1000 exemples
```

### 4. Reprendre après déconnexion
Le script reprend automatiquement depuis le dernier checkpoint!
Juste relancer la cellule d'entraînement.

---

## 📊 Code pour Monitoring en Direct

Ajoutez cette cellule pour voir la progression:

```python
import time
import os
from IPython.display import clear_output

def monitor_training():
    log_file = "/content/drive/MyDrive/medical-sft/logs/training_log.txt"
    
    while True:
        clear_output(wait=True)
        
        # Afficher les dernières lignes du log
        if os.path.exists(log_file):
            !tail -n 30 {log_file}
        
        # Afficher l'utilisation GPU
        print("\n" + "="*60)
        print("GPU STATUS:")
        !nvidia-smi --query-gpu=utilization.gpu,memory.used,memory.total --format=csv
        
        print("\n" + "="*60)
        print("Rafraîchissement dans 60 secondes...")
        time.sleep(60)

# Lancer le monitoring
monitor_training()
```

---

## 🆘 Dépannage Rapide

### Problème: "CUDA out of memory"
**Solution**:
```python
# Redémarrer le runtime
# Runtime → Restart runtime
# Puis modifier config.yaml:
# - Réduire max_seq_length à 512
# - Réduire lora_r à 8
```

### Problème: "No GPU available"
**Solution**:
```python
# Vérifier:
# Runtime → Change runtime type → GPU (T4)
# Sauvegarder et relancer
```

### Problème: Session expirée
**Solution**:
```python
# Le script reprend automatiquement!
# Juste relancer la cellule d'entraînement
# Il détectera le dernier checkpoint
```

---

## 📥 Télécharger le Modèle Final

Après l'entraînement, téléchargez depuis Drive:

1. Allez dans Google Drive
2. Naviguez vers `Mon Drive/medical-sft/final_model/`
3. Clic droit sur le dossier → Télécharger
4. Utilisez localement avec le code d'inférence

---

## 🎯 Mini-Script Complet pour Colab

Copiez-collez ce script complet dans un nouveau notebook Colab:

```python
# ============================================================================
# MEDICAL-O1 FINE-TUNING - SCRIPT COMPLET POUR COLAB
# ============================================================================

# 1. INSTALLATION
print("📦 Installation des dépendances...")
!pip install -q transformers datasets peft trl bitsandbytes accelerate sentencepiece pyyaml

# 2. SETUP DU PROJET
print("\n📁 Setup du projet...")
# Uploader medical-sft-project.zip via l'interface Colab
# Ou cloner depuis votre repo GitHub

!unzip -q medical-sft-project.zip -d medical-sft-project
%cd medical-sft-project

# 3. MONTER DRIVE
print("\n☁️  Montage de Google Drive...")
from google.colab import drive
drive.mount('/content/drive')

# 4. VÉRIFIER GPU
print("\n🖥️  Vérification GPU...")
import torch
print(f"CUDA disponible: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
else:
    print("❌ ERREUR: Activez le GPU dans Runtime → Change runtime type")

# 5. LANCER L'ENTRAÎNEMENT
print("\n🏋️ Lancement de l'entraînement...")
print("⏳ Ceci prendra ~10-12 heures...")
!python scripts/04_train_model.py

# 6. TESTER LE MODÈLE
print("\n🧪 Test du modèle...")
!python scripts/06_inference.py

print("\n✅ TERMINÉ!")
```

---

**Bon entraînement! 🚀🏥**
