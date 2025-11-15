# MEDICAL-O1 FINE-TUNING - NOTEBOOK COLAB
# Copiez-collez ce code dans un nouveau notebook Google Colab
# ============================================================================

# CELLULE 1: Installation et Configuration
# ============================================================================
print("🚀 MEDICAL-O1 FINE-TUNING PROJECT")
print("="*80)

# Installation des dépendances
print("\n📦 Installation des dépendances...")
!pip install -q transformers datasets peft trl bitsandbytes accelerate sentencepiece pyyaml

# Vérification GPU
import torch
print(f"\n🖥️  PyTorch: {torch.__version__}")
print(f"CUDA disponible: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(f"VRAM: {torch.cuda.get_device_properties(0).total_memory/1024**3:.1f} GB")
else:
    print("⚠️  GPU NON DISPONIBLE!")
    print("Activez le GPU: Runtime → Change runtime type → GPU")

print("\n✅ Installation terminée!")


# CELLULE 2: Monter Google Drive
# ============================================================================
print("☁️  Montage de Google Drive...")
from google.colab import drive
drive.mount('/content/drive')

import os
if os.path.exists('/content/drive/MyDrive'):
    print("✅ Google Drive monté avec succès!")
else:
    print("❌ Erreur: Google Drive non monté")


# CELLULE 3: Setup du Projet
# ============================================================================
print("📁 Configuration du projet...")

# Option A: Si vous avez uploadé le dossier sur Drive
PROJECT_PATH = "/content/drive/MyDrive/medical-sft-project"

# Option B: Si vous uploadez l'archive ZIP
# from google.colab import files
# uploaded = files.upload()  # Choisir medical-sft-project.zip
# !unzip -q medical-sft-project.zip
# PROJECT_PATH = "/content/medical-sft-project"

# Naviguer vers le projet
%cd {PROJECT_PATH}

# Vérifier les fichiers
print("\n📂 Fichiers du projet:")
!ls -lh

print("\n✅ Projet configuré!")


# CELLULE 4: Configuration de l'Entraînement (OPTIONNEL - Personnalisation)
# ============================================================================
# Vous pouvez modifier config.yaml ici si nécessaire

# Exemple: Réduire les paramètres pour test rapide
import yaml

with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Pour test rapide (décommenter si besoin):
# config['dataset']['max_samples'] = 1000  # Seulement 1000 exemples
# config['training']['num_train_epochs'] = 0.1  # 10% d'une epoch
# config['tokenization']['max_seq_length'] = 512  # Réduire si OOM

# Pour économiser mémoire (décommenter si OOM):
# config['tokenization']['max_seq_length'] = 512
# config['qlora']['lora_r'] = 8
# config['training']['gradient_accumulation_steps'] = 8

# Sauvegarder les modifications
with open('config.yaml', 'w') as f:
    yaml.dump(config, f)

print("✅ Configuration personnalisée appliquée!")
print(f"   Modèle: {config['model']['name']}")
print(f"   Max samples: {config['dataset']['max_samples']}")
print(f"   Epochs: {config['training']['num_train_epochs']}")


# CELLULE 5: Lancer l'Entraînement
# ============================================================================
print("🏋️ Lancement de l'entraînement...")
print("="*80)
print("⏳ Durée estimée: 10-12 heures pour 1 epoch complet")
print("💾 Checkpoints sauvegardés automatiquement sur Drive")
print("🔄 Peut reprendre après déconnexion")
print("="*80)
print()

# IMPORTANT: Cette cellule prendra plusieurs heures!
# Le script sauvegarde automatiquement sur Google Drive
!python scripts/04_train_model.py

print("\n🎉 Entraînement terminé!")


# CELLULE 6: Surveillance de l'Entraînement (Optionnel - à exécuter en parallèle)
# ============================================================================
# Exécutez cette cellule pendant l'entraînement pour voir la progression

import time
from IPython.display import clear_output

def monitor_training():
    """Affiche les statistiques d'entraînement en temps réel"""
    log_file = "/content/drive/MyDrive/medical-sft/logs/training_log.txt"
    
    while True:
        clear_output(wait=True)
        
        print("="*80)
        print("📊 MONITORING DE L'ENTRAÎNEMENT")
        print("="*80)
        
        # GPU Stats
        print("\n🖥️  GPU:")
        !nvidia-smi --query-gpu=utilization.gpu,memory.used,memory.total,temperature.gpu --format=csv,noheader
        
        # Logs récents
        print("\n📝 Logs récents:")
        if os.path.exists(log_file):
            !tail -n 20 {log_file}
        else:
            print("   (Logs pas encore disponibles)")
        
        # Checkpoints
        print("\n💾 Checkpoints sauvegardés:")
        checkpoint_dir = "/content/drive/MyDrive/medical-sft/checkpoints"
        if os.path.exists(checkpoint_dir):
            !ls -lh {checkpoint_dir} | tail -5
        
        print("\n" + "="*80)
        print("Rafraîchissement dans 60 secondes... (Ctrl+C pour arrêter)")
        time.sleep(60)

# Démarrer le monitoring (optionnel)
# monitor_training()


# CELLULE 7: Tester le Modèle (Après entraînement)
# ============================================================================
print("🧪 Test du modèle entraîné...")

# Mode 1: Test automatique avec questions prédéfinies
!python scripts/06_inference.py

# Mode 2: Test interactif (décommenter pour utiliser)
# from utils.data_utils import load_config
# from utils.model_utils import load_trained_model
# from scripts.inference import generate_response
# 
# config = load_config("config.yaml")
# base_model_name = config['model']['name']
# adapter_path = config['paths']['gdrive_root'] + "/final_model"
# 
# model, tokenizer = load_trained_model(base_model_name, adapter_path)
# model = model.cuda() if torch.cuda.is_available() else model
# model.eval()
# 
# # Poser une question
# question = "Une patiente de 45 ans présente une douleur thoracique. Que faire?"
# response = generate_response(model, tokenizer, question, max_new_tokens=512)
# 
# print("\n" + "="*80)
# print("QUESTION:", question)
# print("-"*80)
# print("RÉPONSE:", response)
# print("="*80)


# CELLULE 8: Télécharger le Modèle Final
# ============================================================================
print("📥 Pour télécharger votre modèle:")
print("\n1. Allez dans Google Drive")
print("2. Naviguez vers: Mon Drive/medical-sft/final_model/")
print("3. Clic droit sur le dossier → Télécharger")
print("\n💡 Vous pouvez ensuite l'utiliser localement!")

# Afficher les statistiques finales
print("\n📊 Statistiques du projet:")
!du -sh /content/drive/MyDrive/medical-sft/*

print("\n✅ Projet terminé!")


# CELLULE 9: Nettoyage (Optionnel)
# ============================================================================
# Exécuter si vous voulez nettoyer l'espace Colab
# (Les fichiers sur Drive restent intacts)

print("🧹 Nettoyage de l'espace Colab...")

# Supprimer les caches
!rm -rf ~/.cache/huggingface
!rm -rf /content/medical-sft-project

# Nettoyer la mémoire GPU
import gc
torch.cuda.empty_cache()
gc.collect()

print("✅ Nettoyage terminé!")
print("💡 Vos fichiers sont sauvegardés sur Google Drive")


# ============================================================================
# FIN DU NOTEBOOK
# ============================================================================
print("\n" + "="*80)
print("🎉 MERCI D'AVOIR UTILISÉ MEDICAL-O1 FINE-TUNING!")
print("="*80)
print("\n📚 Pour en savoir plus:")
print("   - README.md: Documentation complète")
print("   - START_HERE.md: Guide de démarrage")
print("   - QUICK_START_COLAB.md: Astuces Colab")
print("\n⚠️  RAPPEL: Usage éducatif uniquement!")
print("    Ne jamais utiliser pour diagnostic médical réel.")
print("\n🌟 Bon apprentissage!")
