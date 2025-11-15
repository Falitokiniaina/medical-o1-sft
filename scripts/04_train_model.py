"""
Script principal pour l'entraînement du modèle avec QLoRA
Optimisé pour Google Colab gratuit
"""

import os
import sys
import torch
from pathlib import Path

# Ajouter le dossier parent au path
sys.path.append(str(Path(__file__).parent.parent))

from utils.data_utils import load_config, load_medical_dataset, split_dataset
from utils.model_utils import (
    print_gpu_stats,
    create_bnb_config,
    load_model_and_tokenizer,
    create_lora_config,
    apply_lora,
    create_training_args,
    save_model
)
from utils.gdrive_utils import (
    mount_gdrive,
    setup_gdrive_directories,
    sync_to_gdrive,
    find_latest_checkpoint,
    cleanup_old_checkpoints
)

from transformers import Trainer, TrainingArguments
from datasets import Dataset
import json


def prepare_dataset_for_training(dataset, tokenizer, max_length=1024):
    """
    Prépare le dataset en créant un champ 'text' formaté
    
    Args:
        dataset: Dataset brut
        tokenizer: Tokenizer du modèle
        max_length: Longueur max
    
    Returns:
        Dataset avec champ 'text'
    """
    print("\n🔧 Préparation du dataset pour l'entraînement...")
    
    def format_example(example):
        """Formate un exemple avec le template"""
        text = f"""### Question:
{example['Question']}

### Raisonnement:
{example.get('Complex_CoT', '')}

### Réponse:
{example.get('Response', '')}"""
        
        return {"text": text}
    
    # Appliquer le formatage
    formatted_dataset = dataset.map(
        format_example,
        remove_columns=dataset.column_names,
        desc="Formatage des exemples"
    )
    
    print(f"✅ Dataset formaté: {len(formatted_dataset)} exemples")
    print(f"   Exemple de texte: {formatted_dataset[0]['text'][:200]}...")
    
    return formatted_dataset


def main():
    """Fonction principale d'entraînement"""
    
    print("="*80)
    print("🏥 MEDICAL-O1 FINE-TUNING - GOOGLE COLAB")
    print("="*80)
    
    # 1. CHARGEMENT DE LA CONFIGURATION
    print("\n📋 Étape 1/8: Chargement de la configuration")
    config = load_config("config.yaml")
    print("✅ Configuration chargée")
    
    # 2. MONTAGE GOOGLE DRIVE
    print("\n📂 Étape 2/8: Montage de Google Drive")
    mount_gdrive()
    
    # Créer structure de dossiers
    paths = setup_gdrive_directories(config['paths']['gdrive_root'])
    
    # 3. CONFIGURATION GPU
    print("\n🖥️  Étape 3/8: Vérification GPU")
    print_gpu_stats()
    
    if not torch.cuda.is_available():
        print("❌ ERREUR: Aucun GPU disponible!")
        print("💡 Dans Colab: Runtime → Change runtime type → GPU")
        return
    
    # 4. CHARGEMENT DU DATASET
    print("\n📊 Étape 4/8: Chargement du dataset")
    
    dataset = load_medical_dataset(
        dataset_name=config['dataset']['name'],
        subset=config['dataset']['subset'],
        split=config['dataset']['split'],
        max_samples=config['dataset']['max_samples'],
        cache_dir=paths['cache']
    )
    
    # Diviser en train/validation
    dataset_dict = split_dataset(
        dataset,
        test_size=config['dataset']['test_size'],
        seed=config['training']['seed']
    )
    
    # 5. CHARGEMENT DU MODÈLE
    print("\n🤖 Étape 5/8: Chargement du modèle")
    
    # Créer config BitsAndBytes
    bnb_config = create_bnb_config(config)
    
    # Charger modèle et tokenizer
    model, tokenizer = load_model_and_tokenizer(
        model_name=config['model']['name'],
        bnb_config=bnb_config,
        trust_remote_code=config['model']['trust_remote_code'],
        use_cache=config['model']['use_cache']
    )
    
    # Préparer les datasets
    train_dataset = prepare_dataset_for_training(
        dataset_dict['train'],
        tokenizer,
        config['tokenization']['max_seq_length']
    )
    
    eval_dataset = prepare_dataset_for_training(
        dataset_dict['validation'],
        tokenizer,
        config['tokenization']['max_seq_length']
    )
    
    # 6. APPLICATION DE LORA
    print("\n🔧 Étape 6/8: Application de LoRA")
    
    lora_config = create_lora_config(config)
    model = apply_lora(model, lora_config)
    
    # 7. CONFIGURATION DE L'ENTRAÎNEMENT
    print("\n⚙️  Étape 7/8: Configuration de l'entraînement")
    
    # Vérifier s'il existe un checkpoint
    latest_checkpoint = find_latest_checkpoint(paths['checkpoints'])
    resume_from_checkpoint = latest_checkpoint is not None
    
    if resume_from_checkpoint:
        print(f"♻️  Reprise depuis checkpoint: {latest_checkpoint}")
    
    # Créer les arguments d'entraînement
    training_args = create_training_args(
        config=config,
        output_dir=paths['checkpoints']
    )
    
    # Créer le trainer
    from trl import SFTTrainer
    
    trainer = SFTTrainer(
        model=model,
        tokenizer=tokenizer,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset,
        max_seq_length=config['tokenization']['max_seq_length'],
        dataset_text_field="text",
        packing=False
    )
    
    print("✅ Trainer créé")
    
    # 8. ENTRAÎNEMENT
    print("\n🏋️ Étape 8/8: ENTRAÎNEMENT")
    print("="*80)
    print("⏳ Ceci peut prendre plusieurs heures...")
    print("💡 Colab gratuit: ~10-12h pour 1 epoch sur Qwen2.5-1.5B")
    print("💾 Checkpoints sauvegardés automatiquement tous les", config['training']['save_steps'], "steps")
    print("="*80)
    
    try:
        # Lancer l'entraînement
        train_result = trainer.train(
            resume_from_checkpoint=latest_checkpoint if resume_from_checkpoint else None
        )
        
        print("\n" + "="*80)
        print("🎉 ENTRAÎNEMENT TERMINÉ!")
        print("="*80)
        
        # Afficher les métriques finales
        print("\n📊 Métriques finales:")
        for key, value in train_result.metrics.items():
            print(f"   {key}: {value}")
        
        # Sauvegarder les métriques
        metrics_path = os.path.join(paths['logs'], 'training_metrics.json')
        with open(metrics_path, 'w') as f:
            json.dump(train_result.metrics, f, indent=2)
        
        # Sauvegarder le modèle final
        print("\n💾 Sauvegarde du modèle final...")
        final_model_path = paths['final_model']
        save_model(model, tokenizer, final_model_path)
        
        # Synchroniser vers Drive
        print("\n☁️  Synchronisation finale vers Google Drive...")
        sync_to_gdrive(final_model_path, final_model_path)
        
        # Nettoyer les anciens checkpoints
        cleanup_old_checkpoints(
            paths['checkpoints'],
            keep_last=config['training']['save_total_limit']
        )
        
        print("\n" + "="*80)
        print("✅ PROCESSUS TERMINÉ AVEC SUCCÈS!")
        print("="*80)
        print(f"\n📁 Modèle final disponible dans:")
        print(f"   {final_model_path}")
        print(f"\n💡 Pour utiliser le modèle:")
        print(f"   1. Téléchargez le dossier depuis Google Drive")
        print(f"   2. Utilisez le script 06_inference.py pour tester")
        
    except KeyboardInterrupt:
        print("\n⚠️  Entraînement interrompu par l'utilisateur")
        print("💾 Le dernier checkpoint est sauvegardé dans:", paths['checkpoints'])
        
    except Exception as e:
        print(f"\n❌ ERREUR pendant l'entraînement: {e}")
        print("💾 Vérifiez le dernier checkpoint dans:", paths['checkpoints'])
        raise
    
    finally:
        # Libérer la mémoire GPU
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
            print("\n🧹 Mémoire GPU nettoyée")
        
        print_gpu_stats()


if __name__ == "__main__":
    main()
