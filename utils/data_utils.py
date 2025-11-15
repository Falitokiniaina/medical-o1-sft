"""
Utilitaires pour le traitement des données médicales
"""

import json
from typing import Dict, List, Optional, Union
from datasets import Dataset, DatasetDict, load_dataset
import yaml


def load_config(config_path: str = "config.yaml") -> Dict:
    """Charge la configuration depuis le fichier YAML"""
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    return config


def load_medical_dataset(
    dataset_name: str,
    subset: Optional[str] = None,
    split: str = "train",
    max_samples: Optional[int] = None,
    cache_dir: Optional[str] = None
) -> Dataset:
    """
    Charge le dataset medical-o1-reasoning-SFT
    
    Args:
        dataset_name: Nom du dataset sur HuggingFace
        subset: Sous-ensemble spécifique (medical_o1_sft, medical_o1_sft_Chinese, etc.)
        split: Split à charger (train, test, validation)
        max_samples: Nombre maximum d'exemples (None = tous)
        cache_dir: Dossier de cache
    
    Returns:
        Dataset chargé
    """
    print(f"📥 Chargement du dataset: {dataset_name}")
    
    # Charger le dataset
    if subset:
        dataset = load_dataset(
            dataset_name,
            subset,
            split=split,
            cache_dir=cache_dir
        )
    else:
        dataset = load_dataset(
            dataset_name,
            split=split,
            cache_dir=cache_dir
        )
    
    print(f"✅ Dataset chargé: {len(dataset)} exemples")
    
    # Limiter le nombre d'exemples si spécifié
    if max_samples and max_samples < len(dataset):
        dataset = dataset.select(range(max_samples))
        print(f"🔄 Dataset réduit à {max_samples} exemples")
    
    return dataset


def format_prompt(
    question: str,
    complex_cot: str = "",
    response: str = "",
    template: Optional[str] = None
) -> str:
    """
    Formate un exemple médical selon le template
    
    Args:
        question: Question médicale
        complex_cot: Chain-of-Thought complexe (raisonnement)
        response: Réponse finale
        template: Template personnalisé (optionnel)
    
    Returns:
        Prompt formaté
    """
    if template is None:
        template = """### Question:
{question}

### Raisonnement:
{complex_cot}

### Réponse:
{response}"""
    
    return template.format(
        question=question,
        complex_cot=complex_cot,
        response=response
    )


def preprocess_function(
    examples: Dict,
    tokenizer,
    max_length: int = 1024,
    template: Optional[str] = None
) -> Dict:
    """
    Prétraite un batch d'exemples pour l'entraînement
    
    Args:
        examples: Batch d'exemples du dataset
        tokenizer: Tokenizer du modèle
        max_length: Longueur maximale des séquences
        template: Template de prompt
    
    Returns:
        Exemples tokenizés
    """
    # Formater les prompts
    prompts = []
    for i in range(len(examples['Question'])):
        prompt = format_prompt(
            question=examples['Question'][i],
            complex_cot=examples['Complex_CoT'][i] if 'Complex_CoT' in examples else "",
            response=examples['Response'][i] if 'Response' in examples else "",
            template=template
        )
        prompts.append(prompt)
    
    # Tokenizer
    tokenized = tokenizer(
        prompts,
        truncation=True,
        max_length=max_length,
        padding="max_length",
        return_tensors=None
    )
    
    # Ajouter les labels (identiques aux input_ids pour causal LM)
    tokenized["labels"] = tokenized["input_ids"].copy()
    
    return tokenized


def split_dataset(
    dataset: Dataset,
    test_size: float = 0.05,
    seed: int = 42
) -> DatasetDict:
    """
    Divise le dataset en train/validation
    
    Args:
        dataset: Dataset à diviser
        test_size: Proportion pour validation (0.0-1.0)
        seed: Seed pour reproductibilité
    
    Returns:
        DatasetDict avec splits train/validation
    """
    print(f"📊 Division du dataset: {100*(1-test_size):.0f}% train, {100*test_size:.0f}% validation")
    
    split_dataset = dataset.train_test_split(
        test_size=test_size,
        seed=seed
    )
    
    dataset_dict = DatasetDict({
        'train': split_dataset['train'],
        'validation': split_dataset['test']
    })
    
    print(f"✅ Train: {len(dataset_dict['train'])} | Validation: {len(dataset_dict['validation'])}")
    
    return dataset_dict


def analyze_dataset(dataset: Dataset) -> Dict:
    """
    Analyse les statistiques du dataset
    
    Args:
        dataset: Dataset à analyser
    
    Returns:
        Dict avec statistiques
    """
    print("\n📊 Analyse du dataset:")
    print("=" * 60)
    
    stats = {
        'num_examples': len(dataset),
        'columns': dataset.column_names,
    }
    
    # Analyser les longueurs
    if 'Question' in dataset.column_names:
        question_lengths = [len(q) for q in dataset['Question']]
        stats['question_length'] = {
            'min': min(question_lengths),
            'max': max(question_lengths),
            'avg': sum(question_lengths) / len(question_lengths)
        }
        print(f"Question longueur: min={stats['question_length']['min']}, "
              f"max={stats['question_length']['max']}, "
              f"avg={stats['question_length']['avg']:.0f}")
    
    if 'Complex_CoT' in dataset.column_names:
        cot_lengths = [len(c) for c in dataset['Complex_CoT']]
        stats['cot_length'] = {
            'min': min(cot_lengths),
            'max': max(cot_lengths),
            'avg': sum(cot_lengths) / len(cot_lengths)
        }
        print(f"CoT longueur: min={stats['cot_length']['min']}, "
              f"max={stats['cot_length']['max']}, "
              f"avg={stats['cot_length']['avg']:.0f}")
    
    if 'Response' in dataset.column_names:
        response_lengths = [len(r) for r in dataset['Response']]
        stats['response_length'] = {
            'min': min(response_lengths),
            'max': max(response_lengths),
            'avg': sum(response_lengths) / len(response_lengths)
        }
        print(f"Response longueur: min={stats['response_length']['min']}, "
              f"max={stats['response_length']['max']}, "
              f"avg={stats['response_length']['avg']:.0f}")
    
    print("=" * 60)
    
    return stats


def sample_examples(dataset: Dataset, num_samples: int = 3) -> None:
    """
    Affiche quelques exemples du dataset
    
    Args:
        dataset: Dataset à échantillonner
        num_samples: Nombre d'exemples à afficher
    """
    print(f"\n📝 Exemples du dataset (premiers {num_samples}):")
    print("=" * 80)
    
    for i in range(min(num_samples, len(dataset))):
        example = dataset[i]
        print(f"\n--- Exemple {i+1} ---")
        print(f"Question: {example['Question'][:200]}..." if len(example['Question']) > 200 else f"Question: {example['Question']}")
        
        if 'Complex_CoT' in example:
            print(f"CoT: {example['Complex_CoT'][:200]}..." if len(example['Complex_CoT']) > 200 else f"CoT: {example['Complex_CoT']}")
        
        if 'Response' in example:
            print(f"Response: {example['Response'][:200]}..." if len(example['Response']) > 200 else f"Response: {example['Response']}")
        
        print()
    
    print("=" * 80)


def save_processed_dataset(
    dataset: Union[Dataset, DatasetDict],
    save_path: str
) -> None:
    """
    Sauvegarde le dataset traité
    
    Args:
        dataset: Dataset à sauvegarder
        save_path: Chemin de sauvegarde
    """
    print(f"💾 Sauvegarde du dataset vers: {save_path}")
    dataset.save_to_disk(save_path)
    print("✅ Dataset sauvegardé")


def load_processed_dataset(load_path: str) -> Union[Dataset, DatasetDict]:
    """
    Charge un dataset prétraité
    
    Args:
        load_path: Chemin du dataset
    
    Returns:
        Dataset chargé
    """
    print(f"📥 Chargement du dataset depuis: {load_path}")
    dataset = Dataset.load_from_disk(load_path)
    print(f"✅ Dataset chargé: {len(dataset)} exemples")
    return dataset
