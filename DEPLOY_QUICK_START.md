# 🚀 DÉPLOYER SUR GITHUB - GUIDE RAPIDE

## 🎯 3 Méthodes de Déploiement

Choisissez la méthode qui vous convient le mieux:

---

## ⚡ Méthode 1: Script Automatique (LE PLUS RAPIDE)

### 🐧 Sur Linux/Mac

```bash
# 1. Ouvrir un terminal dans le dossier du projet
cd medical-sft-project

# 2. Rendre le script exécutable (si nécessaire)
chmod +x deploy_to_github.sh

# 3. Exécuter le script
./deploy_to_github.sh
```

### 🪟 Sur Windows

```batch
# 1. Ouvrir CMD ou PowerShell dans le dossier du projet
cd medical-sft-project

# 2. Exécuter le script
deploy_to_github.bat
```

**Le script vous demandera:**
- Votre nom d'utilisateur GitHub
- Le nom du repository (ex: medical-o1-sft)
- Votre nom et email (pour Git)
- Confirmation avant chaque étape

**C'est tout! Le script fait le reste automatiquement! ✨**

---

## 📖 Méthode 2: Ligne de Commande Manuelle

### Étape 1: Créer le Repository sur GitHub

1. Allez sur https://github.com
2. Cliquez sur **"New"** (bouton vert)
3. Nom: `medical-o1-sft`
4. Description: `Fine-tuning medical LLMs with QLoRA on Google Colab`
5. **Public** ou **Private** (votre choix)
6. ❌ Ne cochez RIEN (pas de README, .gitignore, ou LICENSE)
7. Cliquez **"Create repository"**

### Étape 2: Commandes Git

```bash
# 1. Aller dans le dossier
cd medical-sft-project

# 2. Initialiser Git
git init

# 3. Configurer votre identité (première fois seulement)
git config --global user.name "Votre Nom"
git config --global user.email "votre.email@example.com"

# 4. Ajouter tous les fichiers
git add .

# 5. Créer le premier commit
git commit -m "Initial commit: Medical-O1 Fine-Tuning Project"

# 6. Ajouter le remote (REMPLACEZ YOUR_USERNAME!)
git remote add origin https://github.com/YOUR_USERNAME/medical-o1-sft.git

# 7. Renommer la branche en main
git branch -M main

# 8. Pousser vers GitHub
git push -u origin main
```

**Authentication:**
- Username: Votre nom d'utilisateur GitHub
- Password: Votre **Personal Access Token** (PAS votre mot de passe!)

---

## 🖱️ Méthode 3: GitHub Desktop (Interface Graphique)

### Installation

1. Téléchargez: https://desktop.github.com/
2. Installez et connectez-vous

### Déploiement

1. **File → Add Local Repository**
2. Sélectionnez le dossier `medical-sft-project`
3. Cliquez **"create a repository"** si demandé
4. **Summary**: "Initial commit: Medical-O1 Fine-Tuning Project"
5. Cliquez **"Commit to main"**
6. Cliquez **"Publish repository"**
7. Nom: `medical-o1-sft`
8. ✅ Cochez **"Keep this code private"** (ou non, selon votre choix)
9. Cliquez **"Publish Repository"**

---

## 🔑 Créer un Personal Access Token

**Obligatoire pour l'authentification HTTPS!**

### Étapes:

1. Allez sur GitHub: https://github.com/settings/tokens
2. Cliquez **"Generate new token"** → **"Generate new token (classic)"**
3. **Note**: "medical-o1-sft deployment"
4. **Expiration**: 90 days (ou No expiration)
5. **Scopes**: Cochez ✅ **`repo`** (accès complet aux repositories)
6. Cliquez **"Generate token"**
7. **COPIEZ LE TOKEN IMMÉDIATEMENT** (vous ne le reverrez plus!)
8. Utilisez ce token comme **mot de passe** lors du `git push`

**💾 Sauvegardez votre token dans un endroit sûr!**

---

## ✅ Vérification

Après le déploiement:

1. **Allez sur:** https://github.com/YOUR_USERNAME/medical-o1-sft
2. **Vérifiez** que tous les fichiers sont présents:
   - ✅ README.md s'affiche
   - ✅ Dossiers: scripts/, utils/, notebooks/
   - ✅ Fichiers: config.yaml, requirements.txt, LICENSE, etc.
3. **Le README** devrait s'afficher automatiquement en bas de page

---

## 🎨 Personnalisation Post-Déploiement

### 1. Ajouter une Description

1. Page du repository → **About** (roue dentée ⚙️)
2. Description: `Fine-tuning medical LLMs with QLoRA on Google Colab`
3. Topics: `machine-learning`, `medical-ai`, `fine-tuning`, `qlora`, `huggingface`
4. **Save changes**

### 2. Ajouter des Badges au README

Éditez `README.md` sur GitHub et ajoutez en haut:

```markdown
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-ee4c2c.svg)
![Colab](https://img.shields.io/badge/Colab-Friendly-orange.svg)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/)
```

### 3. Activer GitHub Pages (Optionnel)

1. Settings → Pages
2. Source: **Deploy from a branch**
3. Branch: **main** / Folder: **/ (root)**
4. Save
5. Votre site sera disponible à: `https://YOUR_USERNAME.github.io/medical-o1-sft/`

---

## 🔄 Mettre à Jour Après Modifications

```bash
# 1. Vérifier les changements
git status

# 2. Ajouter les fichiers modifiés
git add .

# 3. Commit
git commit -m "Description de vos changements"

# 4. Push
git push
```

---

## 🆘 Dépannage Rapide

### "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/medical-o1-sft.git
```

### "Authentication failed"
- Vérifiez que vous utilisez un **Personal Access Token** (pas votre mot de passe!)
- Régénérez un nouveau token si nécessaire

### "Repository not found"
- Vérifiez l'URL du repository
- Assurez-vous que le repository existe sur GitHub
- Vérifiez votre nom d'utilisateur

### Fichier trop gros (> 100MB)
```bash
# Voir les gros fichiers
git ls-files --cached | while read file; do du -h "$file"; done | sort -rh | head -20

# Supprimer du cache
git rm --cached nom_du_fichier

# Ou utiliser Git LFS
git lfs install
git lfs track "*.bin"
```

---

## 📚 Documentation Complète

Pour plus de détails, consultez:
- 📖 **GITHUB_DEPLOYMENT.md** - Guide détaillé
- 🤝 **CONTRIBUTING.md** - Guide de contribution
- 📜 **CODE_OF_CONDUCT.md** - Code de conduite
- 📄 **LICENSE** - Licence MIT

---

## 🌟 Partagez Votre Projet!

Une fois déployé:

### Sur les Réseaux Sociaux

```
🏥 Nouveau projet open-source: Fine-tuning de LLM médicaux!

✨ Optimisé pour Google Colab (gratuit)
🧠 Dataset medical-o1-reasoning-SFT
⚡ QLoRA pour efficacité maximale
📚 Documentation complète

👉 https://github.com/YOUR_USERNAME/medical-o1-sft

#MachineLearning #MedicalAI #AI #OpenSource
```

### Sur HuggingFace

Créez un Model Card ou Space qui pointe vers votre GitHub!

### Sur LinkedIn

Ajoutez dans votre section Projets:
- **Nom**: Medical-O1 Fine-Tuning
- **Description**: Open-source project for fine-tuning medical LLMs
- **Technologies**: PyTorch, HuggingFace, QLoRA, Python
- **URL**: https://github.com/YOUR_USERNAME/medical-o1-sft

---

## ✅ Checklist Finale

Avant de partager publiquement:

- [ ] README.md personnalisé avec votre nom d'utilisateur
- [ ] Description et topics ajoutés sur GitHub
- [ ] Badges ajoutés au README
- [ ] LICENSE présent
- [ ] Pas de données sensibles dans le code
- [ ] Tous les fichiers nécessaires présents
- [ ] Code testé et fonctionnel
- [ ] Documentation claire et complète

---

**🎉 Félicitations! Votre projet est sur GitHub!**

**Questions?** Consultez `GITHUB_DEPLOYMENT.md` pour le guide complet.
