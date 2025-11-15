"""
Utilitaires pour la gestion de Google Drive dans Colab
"""

import os
import shutil
from pathlib import Path
from typing import Optional
import time


def mount_gdrive(mount_point: str = "/content/drive") -> bool:
    """
    Monte Google Drive dans Colab
    
    Args:
        mount_point: Point de montage
    
    Returns:
        True si succès, False sinon
    """
    try:
        from google.colab import drive
        
        print("📂 Montage de Google Drive...")
        drive.mount(mount_point, force_remount=False)
        print(f"✅ Google Drive monté à: {mount_point}")
        return True
    
    except Exception as e:
        print(f"❌ Erreur lors du montage de Google Drive: {e}")
        return False


def setup_gdrive_directories(gdrive_root: str) -> dict:
    """
    Crée la structure de dossiers dans Google Drive
    
    Args:
        gdrive_root: Racine du projet dans Drive
    
    Returns:
        Dict avec les chemins créés
    """
    print(f"\n📁 Configuration des dossiers dans Drive: {gdrive_root}")
    
    paths = {
        'root': gdrive_root,
        'checkpoints': os.path.join(gdrive_root, 'checkpoints'),
        'final_model': os.path.join(gdrive_root, 'final_model'),
        'logs': os.path.join(gdrive_root, 'logs'),
        'cache': os.path.join(gdrive_root, 'cache'),
        'datasets': os.path.join(gdrive_root, 'datasets')
    }
    
    # Créer tous les dossiers
    for name, path in paths.items():
        os.makedirs(path, exist_ok=True)
        print(f"   ✓ {name}: {path}")
    
    print("✅ Structure de dossiers créée")
    
    return paths


def sync_to_gdrive(
    source_dir: str,
    dest_dir: str,
    delete_source: bool = False
) -> None:
    """
    Synchronise un dossier local vers Google Drive
    
    Args:
        source_dir: Dossier source (local)
        dest_dir: Dossier destination (Drive)
        delete_source: Supprimer source après copie
    """
    print(f"\n🔄 Synchronisation vers Drive...")
    print(f"   Source: {source_dir}")
    print(f"   Destination: {dest_dir}")
    
    try:
        # Créer le dossier destination si nécessaire
        os.makedirs(dest_dir, exist_ok=True)
        
        # Copier le contenu
        if os.path.isdir(source_dir):
            # Copier récursivement
            for item in os.listdir(source_dir):
                source_item = os.path.join(source_dir, item)
                dest_item = os.path.join(dest_dir, item)
                
                if os.path.isdir(source_item):
                    shutil.copytree(source_item, dest_item, dirs_exist_ok=True)
                else:
                    shutil.copy2(source_item, dest_item)
        else:
            # Copier fichier unique
            shutil.copy2(source_dir, dest_dir)
        
        print(f"✅ Synchronisation réussie")
        
        # Supprimer la source si demandé
        if delete_source and os.path.exists(source_dir):
            if os.path.isdir(source_dir):
                shutil.rmtree(source_dir)
            else:
                os.remove(source_dir)
            print(f"   🗑️  Source supprimée")
    
    except Exception as e:
        print(f"❌ Erreur lors de la synchronisation: {e}")


def sync_from_gdrive(
    source_dir: str,
    dest_dir: str
) -> None:
    """
    Synchronise depuis Google Drive vers local
    
    Args:
        source_dir: Dossier source (Drive)
        dest_dir: Dossier destination (local)
    """
    print(f"\n⬇️  Synchronisation depuis Drive...")
    print(f"   Source: {source_dir}")
    print(f"   Destination: {dest_dir}")
    
    try:
        # Créer le dossier destination
        os.makedirs(dest_dir, exist_ok=True)
        
        # Copier le contenu
        if os.path.isdir(source_dir):
            for item in os.listdir(source_dir):
                source_item = os.path.join(source_dir, item)
                dest_item = os.path.join(dest_dir, item)
                
                if os.path.isdir(source_item):
                    shutil.copytree(source_item, dest_item, dirs_exist_ok=True)
                else:
                    shutil.copy2(source_item, dest_item)
        else:
            shutil.copy2(source_dir, dest_dir)
        
        print(f"✅ Synchronisation réussie")
    
    except Exception as e:
        print(f"❌ Erreur lors de la synchronisation: {e}")


def find_latest_checkpoint(checkpoints_dir: str) -> Optional[str]:
    """
    Trouve le dernier checkpoint disponible
    
    Args:
        checkpoints_dir: Dossier contenant les checkpoints
    
    Returns:
        Chemin du dernier checkpoint ou None
    """
    if not os.path.exists(checkpoints_dir):
        return None
    
    # Lister tous les checkpoints
    checkpoints = []
    for item in os.listdir(checkpoints_dir):
        item_path = os.path.join(checkpoints_dir, item)
        if os.path.isdir(item_path) and item.startswith('checkpoint-'):
            try:
                step_num = int(item.split('-')[1])
                checkpoints.append((step_num, item_path))
            except (IndexError, ValueError):
                continue
    
    if not checkpoints:
        return None
    
    # Trier et retourner le plus récent
    checkpoints.sort(reverse=True)
    latest_checkpoint = checkpoints[0][1]
    
    print(f"📍 Dernier checkpoint trouvé: {latest_checkpoint}")
    
    return latest_checkpoint


def cleanup_old_checkpoints(
    checkpoints_dir: str,
    keep_last: int = 3
) -> None:
    """
    Nettoie les anciens checkpoints pour économiser l'espace
    
    Args:
        checkpoints_dir: Dossier des checkpoints
        keep_last: Nombre de checkpoints récents à conserver
    """
    if not os.path.exists(checkpoints_dir):
        return
    
    print(f"\n🧹 Nettoyage des anciens checkpoints (garder les {keep_last} derniers)...")
    
    # Lister tous les checkpoints
    checkpoints = []
    for item in os.listdir(checkpoints_dir):
        item_path = os.path.join(checkpoints_dir, item)
        if os.path.isdir(item_path) and item.startswith('checkpoint-'):
            try:
                step_num = int(item.split('-')[1])
                checkpoints.append((step_num, item_path))
            except (IndexError, ValueError):
                continue
    
    # Trier par numéro de step (du plus récent au plus ancien)
    checkpoints.sort(reverse=True)
    
    # Supprimer les anciens
    deleted_count = 0
    for i, (step_num, checkpoint_path) in enumerate(checkpoints):
        if i >= keep_last:
            try:
                shutil.rmtree(checkpoint_path)
                print(f"   🗑️  Supprimé: checkpoint-{step_num}")
                deleted_count += 1
            except Exception as e:
                print(f"   ⚠️  Erreur suppression {checkpoint_path}: {e}")
    
    if deleted_count > 0:
        print(f"✅ {deleted_count} ancien(s) checkpoint(s) supprimé(s)")
    else:
        print("✅ Aucun checkpoint à supprimer")


def get_directory_size(directory: str) -> float:
    """
    Calcule la taille d'un dossier en GB
    
    Args:
        directory: Chemin du dossier
    
    Returns:
        Taille en GB
    """
    total_size = 0
    
    try:
        for dirpath, dirnames, filenames in os.walk(directory):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                if os.path.exists(filepath):
                    total_size += os.path.getsize(filepath)
    except Exception as e:
        print(f"Erreur calcul taille: {e}")
    
    return total_size / (1024**3)  # Convertir en GB


def print_storage_info(paths: dict) -> None:
    """
    Affiche les informations de stockage
    
    Args:
        paths: Dict des chemins à analyser
    """
    print("\n💾 Informations de stockage:")
    print("=" * 60)
    
    for name, path in paths.items():
        if os.path.exists(path):
            size = get_directory_size(path)
            print(f"{name:.<20} {size:>8.2f} GB  ({path})")
        else:
            print(f"{name:.<20} {'N/A':>8}     ({path})")
    
    print("=" * 60)


def backup_config(config_path: str, backup_dir: str) -> None:
    """
    Sauvegarde le fichier de configuration
    
    Args:
        config_path: Chemin du fichier config
        backup_dir: Dossier de backup
    """
    if not os.path.exists(config_path):
        return
    
    os.makedirs(backup_dir, exist_ok=True)
    
    # Créer nom avec timestamp
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    backup_name = f"config_backup_{timestamp}.yaml"
    backup_path = os.path.join(backup_dir, backup_name)
    
    shutil.copy2(config_path, backup_path)
    print(f"✅ Configuration sauvegardée: {backup_path}")


class AutoSaver:
    """Classe pour auto-sauvegarder périodiquement sur Drive"""
    
    def __init__(self, source_dir: str, dest_dir: str, frequency: int = 500):
        """
        Initialise l'auto-saver
        
        Args:
            source_dir: Dossier source
            dest_dir: Dossier destination Drive
            frequency: Fréquence de sauvegarde (en steps)
        """
        self.source_dir = source_dir
        self.dest_dir = dest_dir
        self.frequency = frequency
        self.last_save_step = 0
    
    def should_save(self, current_step: int) -> bool:
        """Vérifie si il faut sauvegarder"""
        return (current_step - self.last_save_step) >= self.frequency
    
    def save(self, current_step: int) -> None:
        """Effectue la sauvegarde"""
        if self.should_save(current_step):
            sync_to_gdrive(self.source_dir, self.dest_dir, delete_source=False)
            self.last_save_step = current_step
            print(f"💾 Auto-sauvegarde effectuée à step {current_step}")
