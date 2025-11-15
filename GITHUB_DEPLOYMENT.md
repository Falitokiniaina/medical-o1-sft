# 🚀 Guide de Déploiement sur GitHub

Ce guide vous explique comment déployer le projet **Medical-O1 Fine-Tuning** sur votre compte GitHub.

## 📋 Prérequis

Avant de commencer, assurez-vous d'avoir:

- ✅ Un compte GitHub (créez-en un sur https://github.com/signup)
- ✅ Git installé sur votre machine
  - Windows: https://git-scm.com/download/win
  - Mac: `brew install git` ou https://git-scm.com/download/mac
  - Linux: `sudo apt-get install git` ou équivalent

Vérifiez que Git est installé:
```bash
git --version
```

## 🔧 Option 1: Déploiement via Ligne de Commande (Recommandé)

### Étape 1: Créer le Repository sur GitHub

1. **Connectez-vous** à GitHub: https://github.com
2. **Cliquez** sur le bouton **"New"** (ou le "+" en haut à droite → New repository)
3. **Remplissez** les informations:
   - Repository name: `medical-o1-sft` (ou autre nom de votre choix)
   - Description: `Fine-tuning medical LLMs on Google Colab with QLoRA`
   - Public ou Private (votre choix)
   - ❌ **NE PAS** cocher "Initialize with README" (on a déjà les fichiers)
   - ❌ **NE PAS** ajouter .gitignore (on en a déjà un)
   - ❌ **NE PAS** choisir de licence (on a déjà LICENSE)
4. **Cliquez** sur "Create repository"

### Étape 2: Configurer Git (première fois seulement)

Si c'est votre première utilisation de Git:

```bash
# Configurez votre nom
git config --global user.name "Votre Nom"

# Configurez votre email (utilisez celui de votre compte GitHub)
git config --global user.email "votre.email@example.com"
```

### Étape 3: Initialiser et Pousser le Projet

Ouvrez un terminal et exécutez ces commandes:

```bash
# 1. Allez dans le dossier du projet
cd /chemin/vers/medical-sft-project

# 2. Initialisez Git
git init

# 3. Ajoutez tous les fichiers
git add .

# 4. Créez le premier commit
git commit -m "Initial commit: Medical-O1 Fine-Tuning project"

# 5. Ajoutez l'origine remote (REMPLACEZ YOUR_USERNAME et REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/medical-o1-sft.git

# 6. Renommez la branche en 'main' (si nécessaire)
git branch -M main

# 7. Poussez vers GitHub
git push -u origin main
```

**Remplacez** `YOUR_USERNAME` par votre nom d'utilisateur GitHub!

### Étape 4: Authentification GitHub

Lors du `git push`, GitHub vous demandera de vous authentifier:

#### Option A: HTTPS avec Token Personnel (Recommandé)

1. Allez sur GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Cliquez "Generate new token (classic)"
3. Donnez un nom (ex: "medical-o1-sft")
4. Cochez `repo` (accès complet au repository)
5. Cliquez "Generate token"
6. **COPIEZ** le token (vous ne le reverrez plus!)
7. Utilisez ce token comme mot de passe lors du `git push`

#### Option B: SSH (Plus avancé)

Si vous préférez SSH, suivez: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### Étape 5: Vérification

1. **Rafraîchissez** la page de votre repository GitHub
2. **Vérifiez** que tous les fichiers sont présents
3. **Vérifiez** que le README.md s'affiche correctement

✅ **C'est fait!** Votre projet est maintenant sur GitHub!

---

## 🖱️ Option 2: Déploiement via GitHub Desktop (Interface Graphique)

### Étape 1: Installer GitHub Desktop

1. Téléchargez: https://desktop.github.com/
2. Installez et connectez-vous avec votre compte GitHub

### Étape 2: Créer le Repository

1. Ouvrez GitHub Desktop
2. Cliquez **File → New repository**
3. Remplissez:
   - Name: `medical-o1-sft`
   - Description: `Fine-tuning medical LLMs on Google Colab`
   - Local path: Choisissez où créer le dossier
   - ❌ Ne pas cocher "Initialize with README"
4. Cliquez **Create repository**

### Étape 3: Copier les Fichiers

1. Ouvrez le dossier du repository (clic droit sur le repo → Show in Explorer/Finder)
2. Copiez tous les fichiers du projet `medical-sft-project` dans ce dossier
3. Retournez dans GitHub Desktop
4. Vous verrez tous les fichiers listés dans "Changes"

### Étape 4: Commit et Push

1. Entrez un commit message: `Initial commit: Medical-O1 Fine-Tuning project`
2. Cliquez **Commit to main**
3. Cliquez **Publish repository**
4. Choisissez Public ou Private
5. Décochez "Keep this code private" si vous voulez un repo public
6. Cliquez **Publish repository**

✅ **Terminé!** Votre projet est sur GitHub!

---

## 🌐 Option 3: Upload Direct (Rapide mais limité)

### Pour petits projets ou test rapide

1. Créez un nouveau repository sur GitHub (comme Étape 1 de l'Option 1)
2. Une fois créé, cliquez sur **"uploading an existing file"**
3. Glissez-déposez TOUS les fichiers du projet
4. Entrez un commit message
5. Cliquez **Commit changes**

⚠️ **Limitation**: Ne peut pas uploader des dossiers vides ou structure complexe facilement.

---

## 📝 Personnalisation du README

Après le déploiement, personnalisez votre README:

1. Éditez `README.md` sur GitHub (cliquez sur le fichier → Edit)
2. Remplacez les placeholders:
   - Ajoutez des badges (voir section ci-dessous)
   - Ajoutez votre nom/organisation
   - Ajoutez des liens vers votre profil
3. Commit les changements

### Badges Recommandés

Ajoutez ces badges en haut du README.md:

```markdown
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-ee4c2c.svg)
![Colab](https://img.shields.io/badge/Colab-Friendly-orange.svg)
![HuggingFace](https://img.shields.io/badge/🤗-HuggingFace-yellow.svg)
![Medical AI](https://img.shields.io/badge/Medical-AI-green.svg)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/medical-o1-sft/blob/main/notebooks/medical_sft.ipynb)
```

**Remplacez** `YOUR_USERNAME` par votre nom d'utilisateur!

---

## 🔄 Mises à Jour Futures

### Après modifications locales

```bash
# 1. Vérifier les changements
git status

# 2. Ajouter les fichiers modifiés
git add .
# ou fichier spécifique
git add fichier.py

# 3. Commit
git commit -m "Description des changements"

# 4. Pousser vers GitHub
git push
```

### Synchroniser avec le repo distant

```bash
# Récupérer les dernières modifications
git pull
```

---

## 🌟 Bonnes Pratiques GitHub

### Structure des Commits

Utilisez des messages clairs:

```bash
# ✅ Bon
git commit -m "feat: add support for Llama-3 models"
git commit -m "fix: resolve OOM error in training loop"
git commit -m "docs: update installation instructions"

# ❌ Mauvais
git commit -m "update"
git commit -m "fix bug"
git commit -m "changes"
```

### Branches

Pour des fonctionnalités importantes:

```bash
# Créer une branche
git checkout -b feature/nouvelle-fonctionnalite

# Travailler sur la branche...

# Pousser la branche
git push -u origin feature/nouvelle-fonctionnalite

# Créer une Pull Request sur GitHub
```

### Fichiers à Ignorer

Le `.gitignore` est déjà configuré pour exclure:
- Modèles entraînés (trop gros)
- Checkpoints
- Caches
- Données sensibles

⚠️ **Ne commitez JAMAIS**:
- Clés API
- Tokens d'authentification
- Données patients
- Informations sensibles

---

## 🎨 Personnalisation du Projet

### 1. Mettre à Jour CITATION.cff

Éditez `CITATION.cff`:

```yaml
authors:
  - given-names: Votre
    family-names: Nom
    email: votre.email@example.com
repository-code: 'https://github.com/YOUR_USERNAME/medical-o1-sft'
url: 'https://github.com/YOUR_USERNAME/medical-o1-sft'
```

### 2. Ajouter un Logo

1. Créez un logo (256x256px recommandé)
2. Nommez-le `logo.png`
3. Placez-le dans un dossier `assets/` ou `.github/`
4. Ajoutez dans le README:

```markdown
<p align="center">
  <img src="assets/logo.png" alt="Medical-O1 Logo" width="200"/>
</p>
```

### 3. GitHub Pages (Optionnel)

Pour créer un site web:

1. Repo Settings → Pages
2. Source: Deploy from a branch
3. Branch: main, folder: /docs
4. Créez un dossier `docs/` avec `index.html`

---

## 🚨 Dépannage

### Erreur: "remote origin already exists"

```bash
# Supprimez l'origine existante
git remote remove origin

# Ajoutez la nouvelle
git remote add origin https://github.com/YOUR_USERNAME/medical-o1-sft.git
```

### Erreur: "failed to push"

```bash
# Forcez le push (soyez prudent!)
git push -f origin main

# Ou tirez d'abord les changements
git pull origin main --rebase
git push origin main
```

### Fichiers trop gros

GitHub refuse les fichiers > 100MB. Pour les gros modèles:

1. Utilisez **Git LFS** (Large File Storage): https://git-lfs.github.com/
2. Ou mettez les modèles sur HuggingFace Hub
3. Ou utilisez des services de stockage externes

```bash
# Installer Git LFS
git lfs install

# Suivre les fichiers .bin
git lfs track "*.bin"
git add .gitattributes
```

### Authentification échouée

1. Vérifiez votre token GitHub
2. Régénérez un nouveau token si nécessaire
3. Utilisez GitHub Desktop si problèmes en ligne de commande

---

## 🎯 Checklist de Déploiement

Avant de partager publiquement:

- [ ] README.md personnalisé et complet
- [ ] LICENSE présent et approprié
- [ ] .gitignore configure (pas de données sensibles)
- [ ] CITATION.cff mis à jour avec vos infos
- [ ] Code testé et fonctionnel
- [ ] Documentation claire
- [ ] Pas de tokens/clés hardcodés
- [ ] Badges et shields dans README
- [ ] Exemples d'utilisation fournis
- [ ] CONTRIBUTING.md et CODE_OF_CONDUCT.md présents

---

## 🌍 Partager votre Projet

### Sur les Réseaux Sociaux

```
🏥 Nouveau projet open-source pour le fine-tuning de LLM médicaux!

✨ Fine-tuning facile sur Google Colab (gratuit!)
🧠 Dataset medical-o1-reasoning-SFT (40K exemples)
⚡ QLoRA pour efficacité maximale
📚 Documentation complète

🔗 https://github.com/YOUR_USERNAME/medical-o1-sft

#MachineLearning #MedicalAI #OpenSource #AI
```

### Sur HuggingFace

Créez un Space ou Model Card pointant vers votre GitHub!

### Dans votre CV/Portfolio

Mettez en avant:
- Projet open-source en IA médicale
- X contributeurs (si applicable)
- Y stars GitHub
- Technologies: PyTorch, HuggingFace, QLoRA

---

## 📧 Support

Besoin d'aide?

1. **Issues GitHub**: Pour bugs et questions
2. **Discussions**: Pour conversations générales
3. **Documentation Git**: https://git-scm.com/doc

---

## ✅ Prochaines Étapes

Après le déploiement:

1. ⭐ **Star** votre propre repo (pourquoi pas!)
2. 📢 Partagez avec la communauté
3. 🔔 Activez les notifications (Watch → All activity)
4. 📊 Suivez les analytics (Insights → Traffic)
5. 🤝 Encouragez les contributions (issues, PRs)
6. 🏷️ Créez des releases avec versions
7. 📝 Tenez un CHANGELOG.md à jour

---

**Félicitations! Votre projet est maintenant sur GitHub! 🎉**

Pour toute question, consultez la [documentation GitHub](https://docs.github.com/) ou ouvrez une issue.
