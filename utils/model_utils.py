"""
Utilitaires pour la gestion et l'entraînement du modèle
"""

import os
import torch
from typing import Dict, Optional, Tuple
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    BitsAndBytesConfig,
    TrainingArguments,
    Trainer
)
from peft import (
    LoraConfig,
    get_peft_model,
    prepare_model_for_kbit_training,
    PeftModel
)
from trl import SFTTrainer, DataCollatorForCompletionOnlyLM


def print_gpu_stats():
    """Affiche les statistiques d'utilisation GPU"""
    if torch.cuda.is_available():
        print("\n🖥️  Statistiques GPU:")
        print("=" * 60)
        for i in range(torch.cuda.device_count()):
            print(f"GPU {i}: {torch.cuda.get_device_name(i)}")
            print(f"  Mémoire allouée: {torch.cuda.memory_allocated(i)/1024**3:.2f} GB")
            print(f"  Mémoire réservée: {torch.cuda.memory_reserved(i)/1024**3:.2f} GB")
            print(f"  Mémoire totale: {torch.cuda.get_device_properties(i).total_memory/1024**3:.2f} GB")
        print("=" * 60)
    else:
        print("⚠️  Aucun GPU disponible!")


def create_bnb_config(config: Dict) -> BitsAndBytesConfig:
    """
    Crée la configuration BitsAndBytes pour quantification 4-bit
    
    Args:
        config: Configuration du projet
    
    Returns:
        Configuration BitsAndBytes
    """
    qlora_config = config['qlora']
    
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=qlora_config['load_in_4bit'],
        bnb_4bit_compute_dtype=getattr(torch, qlora_config['bnb_4bit_compute_dtype']),
        bnb_4bit_quant_type=qlora_config['bnb_4bit_quant_type'],
        bnb_4bit_use_double_quant=qlora_config['bnb_4bit_use_double_quant']
    )
    
    print("✅ Configuration BitsAndBytes créée (quantification 4-bit)")
    return bnb_config


def load_model_and_tokenizer(
    model_name: str,
    bnb_config: BitsAndBytesConfig,
    trust_remote_code: bool = True,
    use_cache: bool = False
) -> Tuple[AutoModelForCausalLM, AutoTokenizer]:
    """
    Charge le modèle de base et le tokenizer
    
    Args:
        model_name: Nom du modèle HuggingFace
        bnb_config: Configuration BitsAndBytes
        trust_remote_code: Autoriser code distant
        use_cache: Utiliser le cache du modèle
    
    Returns:
        Tuple (model, tokenizer)
    """
    print(f"\n📥 Chargement du modèle: {model_name}")
    print("⏳ Cela peut prendre quelques minutes...")
    
    # Charger le tokenizer
    tokenizer = AutoTokenizer.from_pretrained(
        model_name,
        trust_remote_code=trust_remote_code
    )
    
    # Ajouter padding token si absent
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
        tokenizer.pad_token_id = tokenizer.eos_token_id
    
    # Charger le modèle avec quantification
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        quantization_config=bnb_config,
        device_map="auto",
        trust_remote_code=trust_remote_code,
        use_cache=use_cache
    )
    
    # Préparer pour k-bit training
    model = prepare_model_for_kbit_training(model)
    
    print(f"✅ Modèle chargé: {model_name}")
    print(f"   Tokenizer vocab size: {len(tokenizer)}")
    print(f"   Model dtype: {model.dtype}")
    
    # Afficher stats GPU
    print_gpu_stats()
    
    return model, tokenizer


def create_lora_config(config: Dict) -> LoraConfig:
    """
    Crée la configuration LoRA
    
    Args:
        config: Configuration du projet
    
    Returns:
        Configuration LoRA
    """
    qlora_config = config['qlora']
    
    lora_config = LoraConfig(
        r=qlora_config['lora_r'],
        lora_alpha=qlora_config['lora_alpha'],
        target_modules=qlora_config['target_modules'],
        lora_dropout=qlora_config['lora_dropout'],
        bias=qlora_config['bias'],
        task_type=qlora_config['task_type']
    )
    
    print("✅ Configuration LoRA créée")
    print(f"   Rank (r): {lora_config.r}")
    print(f"   Alpha: {lora_config.lora_alpha}")
    print(f"   Target modules: {lora_config.target_modules}")
    
    return lora_config


def apply_lora(model: AutoModelForCausalLM, lora_config: LoraConfig) -> AutoModelForCausalLM:
    """
    Applique LoRA au modèle
    
    Args:
        model: Modèle de base
        lora_config: Configuration LoRA
    
    Returns:
        Modèle avec LoRA
    """
    print("\n🔧 Application de LoRA au modèle...")
    model = get_peft_model(model, lora_config)
    
    # Afficher les paramètres entraînables
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total_params = sum(p.numel() for p in model.parameters())
    
    print(f"✅ LoRA appliqué:")
    print(f"   Paramètres entraînables: {trainable_params:,} ({100 * trainable_params / total_params:.2f}%)")
    print(f"   Paramètres totaux: {total_params:,}")
    
    return model


def create_training_args(
    config: Dict,
    output_dir: str
) -> TrainingArguments:
    """
    Crée les arguments d'entraînement
    
    Args:
        config: Configuration du projet
        output_dir: Dossier de sortie
    
    Returns:
        TrainingArguments
    """
    train_config = config['training']
    
    training_args = TrainingArguments(
        # Output
        output_dir=output_dir,
        
        # Training hyperparameters
        learning_rate=train_config['learning_rate'],
        lr_scheduler_type=train_config['lr_scheduler_type'],
        warmup_ratio=train_config['warmup_ratio'],
        weight_decay=train_config['weight_decay'],
        
        # Batch sizes
        per_device_train_batch_size=train_config['per_device_train_batch_size'],
        per_device_eval_batch_size=train_config['per_device_eval_batch_size'],
        gradient_accumulation_steps=train_config['gradient_accumulation_steps'],
        
        # Epochs
        num_train_epochs=train_config['num_train_epochs'],
        max_steps=train_config['max_steps'],
        
        # Optimization
        gradient_checkpointing=train_config['gradient_checkpointing'],
        optim=train_config['optim'],
        fp16=train_config['fp16'],
        bf16=train_config['bf16'],
        
        # Logging
        logging_steps=train_config['logging_steps'],
        logging_dir=f"{output_dir}/logs",
        
        # Saving
        save_steps=train_config['save_steps'],
        save_total_limit=train_config['save_total_limit'],
        save_strategy=train_config['save_strategy'],
        
        # Evaluation
        eval_steps=train_config['eval_steps'],
        evaluation_strategy=train_config['evaluation_strategy'],
        load_best_model_at_end=train_config['load_best_model_at_end'],
        metric_for_best_model=train_config['metric_for_best_model'],
        
        # Misc
        seed=train_config['seed'],
        dataloader_num_workers=train_config['dataloader_num_workers'],
        remove_unused_columns=train_config['remove_unused_columns'],
        report_to=train_config['report_to'],
        
        # Disable tqdm in Colab for cleaner output
        disable_tqdm=False,
    )
    
    print("✅ Arguments d'entraînement créés")
    print(f"   Learning rate: {training_args.learning_rate}")
    print(f"   Batch size effectif: {training_args.per_device_train_batch_size * training_args.gradient_accumulation_steps}")
    print(f"   Epochs: {training_args.num_train_epochs}")
    print(f"   Checkpoints tous les: {training_args.save_steps} steps")
    
    return training_args


def create_trainer(
    model,
    tokenizer,
    training_args: TrainingArguments,
    train_dataset,
    eval_dataset,
    max_seq_length: int = 1024
) -> SFTTrainer:
    """
    Crée le trainer SFT
    
    Args:
        model: Modèle à entraîner
        tokenizer: Tokenizer
        training_args: Arguments d'entraînement
        train_dataset: Dataset d'entraînement
        eval_dataset: Dataset d'évaluation
        max_seq_length: Longueur max séquences
    
    Returns:
        SFTTrainer configuré
    """
    print("\n🏋️ Création du Trainer...")
    
    # Créer le trainer
    trainer = SFTTrainer(
        model=model,
        tokenizer=tokenizer,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset,
        max_seq_length=max_seq_length,
        packing=False,  # Ne pas packer plusieurs exemples ensemble
        dataset_text_field="text"  # Champ contenant le texte
    )
    
    print("✅ Trainer créé et prêt")
    
    return trainer


def save_model(
    model,
    tokenizer,
    output_dir: str
) -> None:
    """
    Sauvegarde le modèle et le tokenizer
    
    Args:
        model: Modèle à sauvegarder
        tokenizer: Tokenizer à sauvegarder
        output_dir: Dossier de destination
    """
    print(f"\n💾 Sauvegarde du modèle vers: {output_dir}")
    
    # Créer le dossier si nécessaire
    os.makedirs(output_dir, exist_ok=True)
    
    # Sauvegarder le modèle
    model.save_pretrained(output_dir)
    
    # Sauvegarder le tokenizer
    tokenizer.save_pretrained(output_dir)
    
    print("✅ Modèle et tokenizer sauvegardés")


def load_trained_model(
    base_model_name: str,
    adapter_path: str,
    device_map: str = "auto"
) -> Tuple[PeftModel, AutoTokenizer]:
    """
    Charge un modèle fine-tuné avec LoRA
    
    Args:
        base_model_name: Nom du modèle de base
        adapter_path: Chemin vers les adaptateurs LoRA
        device_map: Mapping des devices
    
    Returns:
        Tuple (model, tokenizer)
    """
    print(f"\n📥 Chargement du modèle fine-tuné...")
    print(f"   Modèle de base: {base_model_name}")
    print(f"   Adaptateurs: {adapter_path}")
    
    # Charger le tokenizer
    tokenizer = AutoTokenizer.from_pretrained(base_model_name)
    
    # Charger le modèle de base
    base_model = AutoModelForCausalLM.from_pretrained(
        base_model_name,
        device_map=device_map,
        torch_dtype=torch.float16
    )
    
    # Charger les adaptateurs LoRA
    model = PeftModel.from_pretrained(base_model, adapter_path)
    
    print("✅ Modèle fine-tuné chargé")
    
    return model, tokenizer


def compute_metrics(eval_pred):
    """
    Calcule les métriques d'évaluation
    
    Args:
        eval_pred: Prédictions du modèle
    
    Returns:
        Dict de métriques
    """
    predictions, labels = eval_pred
    
    # Perplexité
    loss = torch.nn.functional.cross_entropy(
        torch.tensor(predictions), 
        torch.tensor(labels)
    )
    perplexity = torch.exp(loss).item()
    
    return {
        'perplexity': perplexity
    }
