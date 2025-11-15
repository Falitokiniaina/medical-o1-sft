# 🏥 Medical-O1 Fine-Tuning Project - Colab Free Edition

## 📋 Description
Projet complet pour fine-tuner un modèle de langage sur le dataset **medical-o1-reasoning-SFT** en utilisant **Google Colab gratuit** avec sauvegarde sur **Google Drive**.

### ✨ Caractéristiques
- ✅ Optimisé pour Colab gratuit (GPU T4 avec 15GB VRAM)
- ✅ Utilise QLoRA pour efficacité maximale
- ✅ Sauvegarde automatique sur Google Drive
- ✅ Reprise d'entraînement en cas de déconnexion
- ✅ Support des modèles 1-3B paramètres
- ✅ Scripts modulaires et réutilisables

## 🗂️ Structure du Projet
```
medical-sft-project/
├── README.md                          # Ce fichier
├── requirements.txt                   # Dépendances Python
├── config.yaml                        # Configuration de l'entraînement
├── notebooks/
│   └── medical_sft_colab.ipynb       # Notebook principal pour Colab
├── scripts/
│   ├── 01_setup_environment.py       # Configuration initiale
│   ├── 02_download_dataset.py        # Téléchargement dataset
│   ├── 03_prepare_data.py            # Préparation et formatage
│   ├── 04_train_model.py             # Script d'entraînement QLoRA
│   ├── 05_evaluate_model.py          # Évaluation du modèle
│   └── 06_inference.py               # Tests d'inférence
└── utils/
    ├── __init__.py
    ├── data_utils.py                 # Utilitaires données
    ├── model_utils.py                # Utilitaires modèle
    └── gdrive_utils.py               # Gestion Google Drive
```

## 🚀 Guide de Démarrage Rapide

### Étape 1: Préparer Google Drive
1. Créer un dossier `medical-sft` dans votre Google Drive
2. Ce dossier contiendra les checkpoints et modèles

### Étape 2: Ouvrir le Notebook dans Colab
1. Télécharger `notebooks/medical_sft_colab.ipynb`
2. Ouvrir dans Google Colab: https://colab.research.google.com/
3. Activer le GPU: Runtime → Change runtime type → GPU (T4)
4. Monter Google Drive quand demandé

### Étape 3: Exécuter les Cellules
Suivre l'ordre des cellules dans le notebook:
1. **Installation**: Installe toutes les dépendances
2. **Configuration**: Configure les paramètres d'entraînement
3. **Dataset**: Télécharge et prépare le dataset
4. **Entraînement**: Lance le fine-tuning avec QLoRA
5. **Évaluation**: Teste le modèle entraîné
6. **Sauvegarde**: Sauvegarde le modèle final

## ⚙️ Configuration

### Modèles Recommandés pour Colab Gratuit
- **Qwen/Qwen2.5-1.5B-Instruct** (Recommandé) - ~6GB VRAM
- **microsoft/phi-2** (2.7B) - ~8GB VRAM
- **TinyLlama/TinyLlama-1.1B-Chat-v1.0** - ~5GB VRAM

### Paramètres d'Entraînement par Défaut
```yaml
model_name: "Qwen/Qwen2.5-1.5B-Instruct"
dataset: "FreedomIntelligence/medical-o1-reasoning-SFT"
max_seq_length: 1024
batch_size: 1
gradient_accumulation_steps: 4
learning_rate: 2e-4
num_epochs: 1
lora_r: 16
lora_alpha: 32
```

## 📊 Utilisation Mémoire Estimée

| Modèle | Paramètres | VRAM (QLoRA) | Temps/Epoch* |
|--------|------------|--------------|--------------|
| TinyLlama-1.1B | 1.1B | ~5-6 GB | ~8-10h |
| Qwen2.5-1.5B | 1.5B | ~6-7 GB | ~10-12h |
| Phi-2 | 2.7B | ~8-9 GB | ~15-18h |

*Estimations pour Colab gratuit avec T4

## ⚠️ Limitations Colab Gratuit

### Contraintes
- **Durée de session**: 12 heures maximum
- **RAM**: ~12-13 GB
- **GPU VRAM**: 15-16 GB (T4)
- **Stockage temporaire**: ~80 GB
- **Déconnexions**: Possibles après inactivité

### Solutions Implémentées
1. **Checkpoints fréquents**: Sauvegarde tous les 500 steps sur Drive
2. **Reprise automatique**: Détecte et continue depuis dernier checkpoint
3. **Batch size adaptatif**: Réduit automatiquement si OOM
4. **Gradient checkpointing**: Réduit utilisation mémoire
5. **Quantification 4-bit**: Réduit empreinte mémoire de 75%

## 🔧 Personnalisation

### Changer de Modèle
Modifier dans `config.yaml`:
```yaml
model_name: "votre/modele-choisi"
```

### Ajuster la Mémoire
Si erreurs "Out of Memory":
1. Réduire `max_seq_length` (1024 → 512)
2. Réduire `lora_r` (16 → 8)
3. Augmenter `gradient_accumulation_steps`

### Utiliser Subset du Dataset
Pour tests rapides, modifier dans le script:
```python
dataset = dataset.select(range(1000))  # Premiers 1000 exemples
```

## 📈 Monitoring

Le notebook affiche en temps réel:
- Loss d'entraînement
- Temps par step
- Utilisation mémoire GPU
- Steps restants
- ETA pour fin d'epoch

## 💾 Sauvegarde et Export

### Structure Google Drive
```
/Mon Drive/medical-sft/
├── checkpoints/
│   ├── checkpoint-500/
│   ├── checkpoint-1000/
│   └── ...
├── final_model/
│   ├── adapter_config.json
│   ├── adapter_model.bin
│   └── tokenizer files
└── logs/
    └── training_log.txt
```

### Télécharger le Modèle
Après entraînement, télécharger depuis Drive:
1. Aller dans `/Mon Drive/medical-sft/final_model/`
2. Télécharger tous les fichiers
3. Utiliser localement avec transformers + PEFT

## 🧪 Test du Modèle

### Dans Colab
```python
from scripts.inference import generate_response

question = "Patiente de 45 ans avec douleur thoracique..."
response = generate_response(model, tokenizer, question)
print(response)
```

### En Local (après téléchargement)
```python
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

base_model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
model = PeftModel.from_pretrained(base_model, "./final_model")
tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")

# Inférence
inputs = tokenizer("Question médicale...", return_tensors="pt")
outputs = model.generate(**inputs, max_length=512)
print(tokenizer.decode(outputs[0]))
```

## 🐛 Dépannage

### Problème: Session Colab se déconnecte
**Solution**: 
- Utiliser l'extension "Colab Auto-Refresh"
- Réexécuter la cellule d'entraînement (reprendra automatiquement)

### Problème: Out of Memory (OOM)
**Solutions**:
1. Redémarrer le runtime (Runtime → Restart runtime)
2. Réduire `max_seq_length` à 512 ou 768
3. Réduire `lora_r` à 8
4. Essayer un modèle plus petit

### Problème: Dataset trop long à télécharger
**Solution**:
- Utiliser subset: `dataset.select(range(5000))`
- Dataset sera cached après premier téléchargement

### Problème: GPU non disponible
**Solution**:
- Vérifier: Runtime → Change runtime type → GPU
- Parfois Colab limite l'accès GPU gratuit
- Réessayer plus tard ou utiliser Colab Pro

## 📚 Ressources

### Documentation
- [HuggingFace Transformers](https://huggingface.co/docs/transformers)
- [PEFT Library](https://huggingface.co/docs/peft)
- [TRL (Transformer Reinforcement Learning)](https://huggingface.co/docs/trl)

### Datasets
- [medical-o1-reasoning-SFT](https://huggingface.co/datasets/FreedomIntelligence/medical-o1-reasoning-SFT)

### Modèles Compatibles
- [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [Phi-2](https://huggingface.co/microsoft/phi-2)
- [TinyLlama-1.1B](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0)

## 🤝 Contribution

Pour améliorer ce projet:
1. Tester avec différents modèles
2. Optimiser les hyperparamètres
3. Ajouter des métriques d'évaluation
4. Partager vos résultats

## 📄 Licence

Ce projet utilise:
- Dataset medical-o1-reasoning-SFT: Licence selon HuggingFace
- Code du projet: Libre d'utilisation pour recherche et éducation

## ⚖️ Avertissement Médical

⚠️ **IMPORTANT**: Les modèles entraînés sont à des fins de recherche et éducation uniquement. Ne jamais utiliser pour:
- Diagnostic médical réel
- Conseil thérapeutique
- Décisions cliniques

Toujours consulter un professionnel de santé qualifié pour toute question médicale.

## 📧 Support

Pour questions ou problèmes:
1. Vérifier la section Dépannage ci-dessus
2. Consulter les issues GitHub des bibliothèques utilisées
3. Tester avec paramètres réduits d'abord

---

**Bon entraînement! 🚀🏥**
