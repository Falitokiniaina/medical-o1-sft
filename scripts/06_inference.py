"""
Script pour tester le modèle fine-tuné
Permet de générer des réponses à des questions médicales
"""

import os
import sys
import torch
from pathlib import Path
from typing import List, Optional

# Ajouter le dossier parent au path
sys.path.append(str(Path(__file__).parent.parent))

from utils.data_utils import load_config
from utils.model_utils import load_trained_model
from transformers import GenerationConfig


def generate_response(
    model,
    tokenizer,
    question: str,
    max_new_tokens: int = 512,
    temperature: float = 0.7,
    top_p: float = 0.9,
    top_k: int = 50,
    do_sample: bool = True,
    repetition_penalty: float = 1.1
) -> str:
    """
    Génère une réponse à une question médicale
    
    Args:
        model: Modèle fine-tuné
        tokenizer: Tokenizer
        question: Question médicale
        max_new_tokens: Nombre max de tokens à générer
        temperature: Température de sampling
        top_p: Nucleus sampling
        top_k: Top-k sampling
        do_sample: Utiliser le sampling
        repetition_penalty: Pénalité de répétition
    
    Returns:
        Réponse générée
    """
    # Formater le prompt
    prompt = f"""### Question:
{question}

### Raisonnement:
"""
    
    # Tokenizer
    inputs = tokenizer(prompt, return_tensors="pt")
    
    # Déplacer sur GPU si disponible
    if torch.cuda.is_available():
        inputs = {k: v.cuda() for k, v in inputs.items()}
        model = model.cuda()
    
    # Configuration de génération
    gen_config = GenerationConfig(
        max_new_tokens=max_new_tokens,
        temperature=temperature,
        top_p=top_p,
        top_k=top_k,
        do_sample=do_sample,
        repetition_penalty=repetition_penalty,
        pad_token_id=tokenizer.pad_token_id,
        eos_token_id=tokenizer.eos_token_id
    )
    
    # Générer
    print("\n🤔 Génération en cours...")
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            generation_config=gen_config
        )
    
    # Décoder
    generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    # Extraire uniquement la partie générée (après le prompt)
    response = generated_text[len(prompt):]
    
    return response


def interactive_mode(model, tokenizer, config: dict):
    """
    Mode interactif pour poser des questions
    
    Args:
        model: Modèle fine-tuné
        tokenizer: Tokenizer
        config: Configuration
    """
    print("\n" + "="*80)
    print("💬 MODE INTERACTIF - Assistant Médical")
    print("="*80)
    print("Tapez vos questions médicales (ou 'quit' pour quitter)")
    print("-"*80)
    
    gen_config = config['generation']
    
    while True:
        # Demander la question
        print("\n❓ Votre question:")
        question = input("> ")
        
        # Quitter si demandé
        if question.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Au revoir!")
            break
        
        if not question.strip():
            continue
        
        # Générer la réponse
        print("\n" + "-"*80)
        response = generate_response(
            model=model,
            tokenizer=tokenizer,
            question=question,
            max_new_tokens=gen_config['max_new_tokens'],
            temperature=gen_config['temperature'],
            top_p=gen_config['top_p'],
            top_k=gen_config['top_k'],
            do_sample=gen_config['do_sample'],
            repetition_penalty=gen_config['repetition_penalty']
        )
        
        print("🤖 Réponse:")
        print(response)
        print("-"*80)


def batch_test(
    model,
    tokenizer,
    test_questions: List[str],
    config: dict,
    save_results: bool = True,
    output_file: str = "test_results.txt"
):
    """
    Teste le modèle sur une liste de questions
    
    Args:
        model: Modèle fine-tuné
        tokenizer: Tokenizer
        test_questions: Liste de questions
        config: Configuration
        save_results: Sauvegarder les résultats
        output_file: Fichier de sortie
    """
    print("\n" + "="*80)
    print(f"🧪 TEST EN BATCH - {len(test_questions)} questions")
    print("="*80)
    
    gen_config = config['generation']
    results = []
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n[{i}/{len(test_questions)}] Question:")
        print(question)
        
        response = generate_response(
            model=model,
            tokenizer=tokenizer,
            question=question,
            max_new_tokens=gen_config['max_new_tokens'],
            temperature=gen_config['temperature'],
            top_p=gen_config['top_p'],
            top_k=gen_config['top_k'],
            do_sample=gen_config['do_sample'],
            repetition_penalty=gen_config['repetition_penalty']
        )
        
        print(f"\nRéponse:")
        print(response)
        print("-"*80)
        
        results.append({
            'question': question,
            'response': response
        })
    
    # Sauvegarder les résultats
    if save_results:
        print(f"\n💾 Sauvegarde des résultats dans: {output_file}")
        with open(output_file, 'w', encoding='utf-8') as f:
            for i, result in enumerate(results, 1):
                f.write(f"Question {i}:\n")
                f.write(result['question'] + "\n\n")
                f.write("Réponse:\n")
                f.write(result['response'] + "\n\n")
                f.write("="*80 + "\n\n")
        print("✅ Résultats sauvegardés")
    
    return results


def main():
    """Fonction principale"""
    
    print("="*80)
    print("🏥 TEST DU MODÈLE FINE-TUNÉ")
    print("="*80)
    
    # Charger la configuration
    print("\n📋 Chargement de la configuration...")
    config = load_config("config.yaml")
    
    # Chemins
    base_model_name = config['model']['name']
    adapter_path = config['paths']['gdrive_root'] + "/final_model"
    
    # Vérifier si le modèle existe
    if not os.path.exists(adapter_path):
        print(f"❌ ERREUR: Modèle non trouvé dans {adapter_path}")
        print("💡 Assurez-vous d'avoir:")
        print("   1. Entraîné le modèle avec 04_train_model.py")
        print("   2. Monté Google Drive")
        print("   3. Le bon chemin dans config.yaml")
        return
    
    # Charger le modèle
    print(f"\n📥 Chargement du modèle fine-tuné...")
    print(f"   Modèle de base: {base_model_name}")
    print(f"   Adaptateurs: {adapter_path}")
    
    model, tokenizer = load_trained_model(
        base_model_name=base_model_name,
        adapter_path=adapter_path
    )
    
    # Déplacer sur GPU si disponible
    if torch.cuda.is_available():
        model = model.cuda()
        print("✅ Modèle sur GPU")
    else:
        print("⚠️  Modèle sur CPU (plus lent)")
    
    # Mettre en mode évaluation
    model.eval()
    
    # Menu
    print("\n" + "="*80)
    print("Que voulez-vous faire?")
    print("="*80)
    print("1. Mode interactif (poser des questions)")
    print("2. Test batch (questions prédéfinies)")
    print("3. Test question unique")
    print("-"*80)
    
    choice = input("Votre choix (1/2/3): ").strip()
    
    if choice == "1":
        # Mode interactif
        interactive_mode(model, tokenizer, config)
    
    elif choice == "2":
        # Test batch
        test_questions = config['evaluation']['test_prompts']
        
        if not test_questions:
            test_questions = [
                "Une patiente de 45 ans présente une douleur thoracique soudaine. Quel diagnostic différentiel envisager?",
                "Quels sont les symptômes typiques d'un infarctus du myocarde?",
                "Comment interpréter une élévation de la troponine?"
            ]
        
        batch_test(model, tokenizer, test_questions, config)
    
    elif choice == "3":
        # Question unique
        print("\n❓ Entrez votre question:")
        question = input("> ")
        
        if question.strip():
            gen_config = config['generation']
            response = generate_response(
                model=model,
                tokenizer=tokenizer,
                question=question,
                max_new_tokens=gen_config['max_new_tokens'],
                temperature=gen_config['temperature'],
                top_p=gen_config['top_p'],
                top_k=gen_config['top_k'],
                do_sample=gen_config['do_sample'],
                repetition_penalty=gen_config['repetition_penalty']
            )
            
            print("\n" + "="*80)
            print("🤖 RÉPONSE:")
            print("="*80)
            print(response)
            print("="*80)
    
    else:
        print("❌ Choix invalide")
    
    print("\n✅ Terminé!")


if __name__ == "__main__":
    main()
