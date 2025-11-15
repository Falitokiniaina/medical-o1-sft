#!/bin/bash

# Script de déploiement automatique sur GitHub
# Medical-O1 Fine-Tuning Project

set -e  # Arrêter en cas d'erreur

echo "=========================================="
echo "🚀 DÉPLOIEMENT GITHUB AUTOMATIQUE"
echo "=========================================="
echo ""

# Couleurs pour l'affichage
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Fonction d'affichage
print_step() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

# Vérifier que Git est installé
if ! command -v git &> /dev/null; then
    print_error "Git n'est pas installé!"
    echo "Installez Git: https://git-scm.com/downloads"
    exit 1
fi
print_step "Git détecté: $(git --version)"

# Demander les informations GitHub
echo ""
echo "📝 Configuration GitHub"
echo "----------------------------------------"

read -p "Votre nom d'utilisateur GitHub: " GITHUB_USERNAME
read -p "Nom du repository (ex: medical-o1-sft): " REPO_NAME

if [ -z "$GITHUB_USERNAME" ] || [ -z "$REPO_NAME" ]; then
    print_error "Nom d'utilisateur et nom de repository requis!"
    exit 1
fi

REPO_URL="https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

echo ""
print_step "Repository: $REPO_URL"

# Demander confirmation
echo ""
read -p "Voulez-vous continuer? (y/n): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    print_warning "Déploiement annulé"
    exit 0
fi

echo ""
echo "=========================================="
echo "🔧 INITIALISATION DU REPOSITORY"
echo "=========================================="

# Vérifier si Git est déjà initialisé
if [ -d ".git" ]; then
    print_warning "Repository Git déjà initialisé"
    read -p "Voulez-vous réinitialiser? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf .git
        print_step "Repository Git nettoyé"
    fi
fi

# Initialiser Git
if [ ! -d ".git" ]; then
    git init
    print_step "Repository Git initialisé"
fi

# Configurer Git (si pas déjà fait)
if [ -z "$(git config user.name)" ]; then
    read -p "Votre nom (pour Git): " GIT_NAME
    git config user.name "$GIT_NAME"
fi

if [ -z "$(git config user.email)" ]; then
    read -p "Votre email (pour Git): " GIT_EMAIL
    git config user.email "$GIT_EMAIL"
fi

print_step "Configuration Git: $(git config user.name) <$(git config user.email)>"

# Mettre à jour les fichiers avec le nom d'utilisateur
echo ""
echo "=========================================="
echo "📝 PERSONNALISATION DES FICHIERS"
echo "=========================================="

# Mettre à jour CITATION.cff
if [ -f "CITATION.cff" ]; then
    sed -i.bak "s|YOUR_USERNAME|$GITHUB_USERNAME|g" CITATION.cff
    sed -i.bak "s|medical-o1-sft|$REPO_NAME|g" CITATION.cff
    rm -f CITATION.cff.bak
    print_step "CITATION.cff mis à jour"
fi

# Mettre à jour README si nécessaire
if grep -q "YOUR_USERNAME" README.md 2>/dev/null; then
    sed -i.bak "s|YOUR_USERNAME|$GITHUB_USERNAME|g" README.md
    rm -f README.md.bak
    print_step "README.md mis à jour"
fi

echo ""
echo "=========================================="
echo "📦 AJOUT DES FICHIERS"
echo "=========================================="

# Ajouter tous les fichiers
git add .
print_step "Fichiers ajoutés au staging"

# Afficher le statut
echo ""
echo "Fichiers à commiter:"
git status --short

echo ""
read -p "Message de commit (ou Enter pour message par défaut): " COMMIT_MSG

if [ -z "$COMMIT_MSG" ]; then
    COMMIT_MSG="Initial commit: Medical-O1 Fine-Tuning Project"
fi

# Créer le commit
git commit -m "$COMMIT_MSG"
print_step "Commit créé: $COMMIT_MSG"

echo ""
echo "=========================================="
echo "🌐 CONFIGURATION DU REMOTE"
echo "=========================================="

# Vérifier si remote existe déjà
if git remote | grep -q "origin"; then
    print_warning "Remote 'origin' existe déjà"
    git remote set-url origin "$REPO_URL"
    print_step "Remote 'origin' mis à jour"
else
    git remote add origin "$REPO_URL"
    print_step "Remote 'origin' ajouté"
fi

# Renommer la branche en main (si nécessaire)
CURRENT_BRANCH=$(git branch --show-current)
if [ "$CURRENT_BRANCH" != "main" ]; then
    git branch -M main
    print_step "Branche renommée en 'main'"
fi

echo ""
echo "=========================================="
echo "☁️  PUSH VERS GITHUB"
echo "=========================================="

print_warning "GitHub va vous demander de vous authentifier"
print_warning "Utilisez votre Personal Access Token comme mot de passe"
echo ""
echo "Si vous n'avez pas de token:"
echo "1. Allez sur GitHub → Settings → Developer settings"
echo "2. Personal access tokens → Tokens (classic)"
echo "3. Generate new token → cochez 'repo'"
echo ""

read -p "Prêt à pusher? (y/n): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    print_warning "Push annulé. Vous pouvez le faire manuellement avec:"
    echo "git push -u origin main"
    exit 0
fi

# Tenter le push
if git push -u origin main; then
    echo ""
    echo "=========================================="
    echo "🎉 DÉPLOIEMENT RÉUSSI!"
    echo "=========================================="
    echo ""
    print_step "Votre projet est maintenant sur GitHub!"
    echo ""
    echo "🔗 URL du repository:"
    echo "   https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    echo ""
    echo "📝 Prochaines étapes:"
    echo "   1. Visitez votre repository sur GitHub"
    echo "   2. Personnalisez le README.md si nécessaire"
    echo "   3. Ajoutez une description au repository"
    echo "   4. Ajoutez des topics (tags) pour visibilité"
    echo "   5. Partagez avec la communauté!"
    echo ""
else
    echo ""
    print_error "Échec du push"
    echo ""
    echo "🔧 Solutions possibles:"
    echo "   1. Vérifiez que le repository existe sur GitHub"
    echo "   2. Vérifiez vos identifiants GitHub"
    echo "   3. Générez un Personal Access Token si nécessaire"
    echo "   4. Essayez manuellement: git push -u origin main"
    echo ""
    exit 1
fi

echo "=========================================="
echo "✅ SCRIPT TERMINÉ"
echo "=========================================="
