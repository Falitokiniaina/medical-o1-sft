@echo off
REM Script de déploiement automatique sur GitHub pour Windows
REM Medical-O1 Fine-Tuning Project

setlocal enabledelayedexpansion

echo ==========================================
echo 🚀 DÉPLOIEMENT GITHUB AUTOMATIQUE
echo ==========================================
echo.

REM Vérifier que Git est installé
git --version >nul 2>&1
if errorlevel 1 (
    echo [✗] Git n'est pas installé!
    echo Installez Git: https://git-scm.com/downloads
    pause
    exit /b 1
)
echo [✓] Git détecté

REM Demander les informations GitHub
echo.
echo 📝 Configuration GitHub
echo ----------------------------------------

set /p GITHUB_USERNAME="Votre nom d'utilisateur GitHub: "
set /p REPO_NAME="Nom du repository (ex: medical-o1-sft): "

if "%GITHUB_USERNAME%"=="" (
    echo [✗] Nom d'utilisateur requis!
    pause
    exit /b 1
)

if "%REPO_NAME%"=="" (
    echo [✗] Nom de repository requis!
    pause
    exit /b 1
)

set REPO_URL=https://github.com/%GITHUB_USERNAME%/%REPO_NAME%.git

echo.
echo [✓] Repository: %REPO_URL%

REM Demander confirmation
echo.
set /p CONFIRM="Voulez-vous continuer? (y/n): "
if /i not "%CONFIRM%"=="y" (
    echo [!] Déploiement annulé
    pause
    exit /b 0
)

echo.
echo ==========================================
echo 🔧 INITIALISATION DU REPOSITORY
echo ==========================================

REM Vérifier si Git est déjà initialisé
if exist ".git" (
    echo [!] Repository Git déjà initialisé
    set /p REINIT="Voulez-vous réinitialiser? (y/n): "
    if /i "!REINIT!"=="y" (
        rmdir /s /q .git
        echo [✓] Repository Git nettoyé
    )
)

REM Initialiser Git
if not exist ".git" (
    git init
    echo [✓] Repository Git initialisé
)

REM Configurer Git (si pas déjà fait)
git config user.name >nul 2>&1
if errorlevel 1 (
    set /p GIT_NAME="Votre nom (pour Git): "
    git config user.name "!GIT_NAME!"
)

git config user.email >nul 2>&1
if errorlevel 1 (
    set /p GIT_EMAIL="Votre email (pour Git): "
    git config user.email "!GIT_EMAIL!"
)

echo [✓] Configuration Git terminée

echo.
echo ==========================================
echo 📦 AJOUT DES FICHIERS
echo ==========================================

REM Ajouter tous les fichiers
git add .
echo [✓] Fichiers ajoutés au staging

REM Afficher le statut
echo.
echo Fichiers à commiter:
git status --short

echo.
set /p COMMIT_MSG="Message de commit (ou Enter pour message par défaut): "

if "%COMMIT_MSG%"=="" (
    set COMMIT_MSG=Initial commit: Medical-O1 Fine-Tuning Project
)

REM Créer le commit
git commit -m "%COMMIT_MSG%"
echo [✓] Commit créé

echo.
echo ==========================================
echo 🌐 CONFIGURATION DU REMOTE
echo ==========================================

REM Vérifier si remote existe déjà
git remote | findstr "origin" >nul
if not errorlevel 1 (
    echo [!] Remote 'origin' existe déjà
    git remote set-url origin %REPO_URL%
    echo [✓] Remote 'origin' mis à jour
) else (
    git remote add origin %REPO_URL%
    echo [✓] Remote 'origin' ajouté
)

REM Renommer la branche en main
git branch -M main
echo [✓] Branche configurée: main

echo.
echo ==========================================
echo ☁️  PUSH VERS GITHUB
echo ==========================================

echo [!] GitHub va vous demander de vous authentifier
echo [!] Utilisez votre Personal Access Token comme mot de passe
echo.
echo Si vous n'avez pas de token:
echo 1. Allez sur GitHub → Settings → Developer settings
echo 2. Personal access tokens → Tokens (classic)
echo 3. Generate new token → cochez 'repo'
echo.

set /p PUSH_CONFIRM="Prêt à pusher? (y/n): "
if /i not "%PUSH_CONFIRM%"=="y" (
    echo [!] Push annulé. Vous pouvez le faire manuellement avec:
    echo git push -u origin main
    pause
    exit /b 0
)

REM Tenter le push
git push -u origin main
if errorlevel 1 (
    echo.
    echo [✗] Échec du push
    echo.
    echo 🔧 Solutions possibles:
    echo    1. Vérifiez que le repository existe sur GitHub
    echo    2. Vérifiez vos identifiants GitHub
    echo    3. Générez un Personal Access Token si nécessaire
    echo    4. Essayez manuellement: git push -u origin main
    echo.
    pause
    exit /b 1
)

echo.
echo ==========================================
echo 🎉 DÉPLOIEMENT RÉUSSI!
echo ==========================================
echo.
echo [✓] Votre projet est maintenant sur GitHub!
echo.
echo 🔗 URL du repository:
echo    https://github.com/%GITHUB_USERNAME%/%REPO_NAME%
echo.
echo 📝 Prochaines étapes:
echo    1. Visitez votre repository sur GitHub
echo    2. Personnalisez le README.md si nécessaire
echo    3. Ajoutez une description au repository
echo    4. Ajoutez des topics (tags) pour visibilité
echo    5. Partagez avec la communauté!
echo.

echo ==========================================
echo ✅ SCRIPT TERMINÉ
echo ==========================================

pause
