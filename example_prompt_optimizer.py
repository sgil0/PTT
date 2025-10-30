"""
Exemples d'utilisation du module d'optimisation de prompts
"""

import os
from prompt_optimizer import PromptOptimizer, optimize_prompt_simple


def example_basic_optimization():
    """Exemple d'optimisation basique d'un prompt."""
    print("=" * 60)
    print("EXEMPLE 1: OPTIMISATION BASIQUE")
    print("=" * 60)

    # Initialisation de l'optimiseur
    # Note: Assurez-vous que OPENAI_API_KEY est définie dans votre environnement
    optimizer = PromptOptimizer(model="gpt-4")

    # Prompt à optimiser
    original_prompt = "Écris-moi du code pour trier une liste"

    # Optimisation
    result = optimizer.optimize_prompt(
        original_prompt=original_prompt,
        objective="Générer du code Python professionnel",
        context="Pour une application de production nécessitant de la performance"
    )

    # Affichage des résultats
    print(f"\nPrompt original:\n{result['original_prompt']}\n")
    print(f"Prompt optimisé:\n{result['optimized_prompt']}\n")
    print(f"Score de qualité: {result['score']}/10\n")

    print("Améliorations apportées:")
    for improvement in result['improvements']:
        print(f"  ✓ {improvement}")

    print("\nSuggestions supplémentaires:")
    for suggestion in result['suggestions']:
        print(f"  → {suggestion}")


def example_quality_analysis():
    """Exemple d'analyse de qualité d'un prompt."""
    print("\n\n" + "=" * 60)
    print("EXEMPLE 2: ANALYSE DE QUALITÉ")
    print("=" * 60)

    optimizer = PromptOptimizer(model="gpt-4")

    prompt_to_analyze = """
    Tu es un assistant IA expert en développement web.
    Aide-moi à créer une application React avec les fonctionnalités suivantes:
    - Authentification utilisateur avec JWT
    - Dashboard avec graphiques
    - API REST pour les données
    Fournis du code propre et commenté avec les meilleures pratiques.
    """

    # Analyse de la qualité
    analysis = optimizer.analyze_prompt_quality(prompt_to_analyze)

    print(f"\nPrompt analysé:\n{prompt_to_analyze}\n")
    print(f"Score de qualité: {analysis['score']}/10\n")

    print("Points forts:")
    for strength in analysis['strengths']:
        print(f"  ✓ {strength}")

    print("\nPoints faibles:")
    for weakness in analysis['weaknesses']:
        print(f"  ✗ {weakness}")

    print("\nRecommandations:")
    for recommendation in analysis['recommendations']:
        print(f"  → {recommendation}")


def example_batch_optimization():
    """Exemple d'optimisation en batch de plusieurs prompts."""
    print("\n\n" + "=" * 60)
    print("EXEMPLE 3: OPTIMISATION EN BATCH")
    print("=" * 60)

    optimizer = PromptOptimizer(model="gpt-4")

    prompts_to_optimize = [
        "Explique-moi la POO",
        "Comment faire une API?",
        "C'est quoi Docker?"
    ]

    # Optimisation en batch
    results = optimizer.batch_optimize(
        prompts=prompts_to_optimize,
        objective="Créer des tutoriels éducatifs",
        context="Pour des développeurs juniors"
    )

    # Affichage des résultats
    for i, result in enumerate(results, 1):
        print(f"\n--- Prompt {i} ---")
        print(f"Original: {result['original_prompt']}")
        print(f"Optimisé: {result['optimized_prompt']}")
        print(f"Score: {result['score']}/10")


def example_simple_function():
    """Exemple d'utilisation de la fonction simple."""
    print("\n\n" + "=" * 60)
    print("EXEMPLE 4: FONCTION SIMPLE")
    print("=" * 60)

    # Utilisation de la fonction simple (pour une optimisation rapide)
    original = "Donne-moi des infos sur le machine learning"

    optimized = optimize_prompt_simple(
        prompt=original,
        model="gpt-4"
    )

    print(f"\nPrompt original: {original}")
    print(f"Prompt optimisé: {optimized}")


def example_with_examples():
    """Exemple d'optimisation avec des exemples de bons prompts."""
    print("\n\n" + "=" * 60)
    print("EXEMPLE 5: OPTIMISATION AVEC EXEMPLES")
    print("=" * 60)

    optimizer = PromptOptimizer(model="gpt-4")

    original_prompt = "Aide-moi avec SQL"

    # Exemples de bons prompts similaires
    good_examples = [
        "Explique-moi les jointures SQL (INNER, LEFT, RIGHT) avec des exemples concrets sur une base de données e-commerce.",
        "Comment optimiser les requêtes SQL pour améliorer les performances? Fournis des techniques spécifiques avec des cas d'usage.",
        "Crée une requête SQL pour analyser les ventes mensuelles avec agrégation et tri, en utilisant une structure de tables réaliste."
    ]

    # Optimisation avec exemples
    result = optimizer.optimize_prompt(
        original_prompt=original_prompt,
        objective="Apprendre SQL de manière pratique",
        context="Pour un développeur backend débutant",
        examples=good_examples
    )

    print(f"\nPrompt original:\n{result['original_prompt']}\n")
    print(f"Prompt optimisé:\n{result['optimized_prompt']}\n")
    print(f"Score: {result['score']}/10")


def example_vector_search():
    """Exemple de recherche de prompts similaires."""
    print("\n\n" + "=" * 60)
    print("EXEMPLE 6: RECHERCHE DE PROMPTS SIMILAIRES")
    print("=" * 60)

    optimizer = PromptOptimizer(model="gpt-4")

    # Collection de prompts existants
    prompt_library = [
        "Explique les principes SOLID en programmation orientée objet avec des exemples Python.",
        "Comment implémenter un design pattern Singleton en JavaScript?",
        "Quelles sont les meilleures pratiques pour structurer une application React?",
        "Crée une API REST avec FastAPI incluant authentification et validation.",
        "Comment optimiser les performances d'une base de données PostgreSQL?"
    ]

    # Création d'un index vectoriel
    print("\nCréation de l'index de prompts...")
    index = optimizer.create_prompt_index(prompt_library)

    # Recherche de prompts similaires
    query = "Je veux apprendre les design patterns en programmation"
    print(f"\nRecherche pour: '{query}'\n")

    similar = optimizer.find_similar_prompts(
        query_prompt=query,
        prompt_index=index,
        top_k=3
    )

    print("Prompts similaires trouvés:")
    for i, prompt in enumerate(similar, 1):
        print(f"  {i}. {prompt}")


if __name__ == "__main__":
    # Vérification de la clé API
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  ATTENTION: La variable d'environnement OPENAI_API_KEY n'est pas définie.")
        print("   Vous pouvez la définir avec:")
        print("   export OPENAI_API_KEY='votre-clé-api'")
        print("\n   Ou créer un fichier .env avec:")
        print("   OPENAI_API_KEY=votre-clé-api")
        exit(1)

    # Exécution des exemples
    try:
        example_basic_optimization()
        example_quality_analysis()
        example_batch_optimization()
        example_simple_function()
        example_with_examples()
        example_vector_search()

        print("\n\n" + "=" * 60)
        print("✓ Tous les exemples ont été exécutés avec succès!")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ Erreur lors de l'exécution: {str(e)}")
        print("Vérifiez que votre clé API OpenAI est valide et que vous avez un crédit suffisant.")
