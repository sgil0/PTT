# Module d'Optimisation de Prompts

Module Python pour optimiser les prompts en utilisant **LlamaIndex** et **OpenAI**.

## 🚀 Fonctionnalités

- **Optimisation de prompts**: Améliore automatiquement vos prompts pour les rendre plus efficaces
- **Analyse de qualité**: Évalue la qualité d'un prompt et fournit des recommandations
- **Optimisation en batch**: Optimise plusieurs prompts à la fois
- **Recherche sémantique**: Trouve des prompts similaires dans une bibliothèque
- **Indexation vectorielle**: Crée des index de prompts pour une recherche rapide

## 📦 Installation

### Prérequis
- Python 3.8 ou supérieur
- Une clé API OpenAI

### Étapes d'installation

1. Installez les dépendances:
```bash
pip install -r requirements.txt
```

2. Configurez votre clé API OpenAI:
```bash
export OPENAI_API_KEY='votre-clé-api'
```

Ou créez un fichier `.env`:
```
OPENAI_API_KEY=votre-clé-api
```

## 📖 Utilisation

### Exemple 1: Optimisation simple

```python
from prompt_optimizer import PromptOptimizer

# Initialisation
optimizer = PromptOptimizer(model="gpt-4")

# Optimisation d'un prompt
result = optimizer.optimize_prompt(
    original_prompt="Écris-moi du code Python",
    objective="Générer du code professionnel",
    context="Pour une application de production"
)

print(f"Prompt optimisé: {result['optimized_prompt']}")
print(f"Score: {result['score']}/10")
```

### Exemple 2: Analyse de qualité

```python
# Analyse d'un prompt existant
analysis = optimizer.analyze_prompt_quality(
    "Explique-moi comment fonctionne React avec des exemples"
)

print(f"Score: {analysis['score']}/10")
print("Forces:", analysis['strengths'])
print("Faiblesses:", analysis['weaknesses'])
print("Recommandations:", analysis['recommendations'])
```

### Exemple 3: Fonction simple

```python
from prompt_optimizer import optimize_prompt_simple

# Optimisation rapide en une ligne
optimized = optimize_prompt_simple(
    "Aide-moi avec Django",
    model="gpt-4"
)
print(optimized)
```

### Exemple 4: Optimisation en batch

```python
prompts = [
    "Explique la POO",
    "Comment faire une API?",
    "C'est quoi Docker?"
]

results = optimizer.batch_optimize(
    prompts=prompts,
    objective="Créer des tutoriels",
    context="Pour des débutants"
)

for result in results:
    print(f"{result['original_prompt']} → {result['optimized_prompt']}")
```

### Exemple 5: Recherche de prompts similaires

```python
# Créer un index de prompts
prompt_library = [
    "Explique les design patterns en Python",
    "Comment créer une API REST avec FastAPI",
    "Optimisation de requêtes SQL"
]

index = optimizer.create_prompt_index(prompt_library)

# Rechercher des prompts similaires
similar = optimizer.find_similar_prompts(
    query_prompt="Je veux apprendre les patterns",
    prompt_index=index,
    top_k=3
)

print("Prompts similaires:", similar)
```

## 🔧 Configuration

### Paramètres du PromptOptimizer

- `api_key` (str, optionnel): Clé API OpenAI
- `model` (str): Modèle à utiliser (défaut: "gpt-4")
  - Options: "gpt-4", "gpt-4-turbo", "gpt-3.5-turbo"
- `temperature` (float): Température de génération (défaut: 0.7)
  - Valeurs plus basses = plus déterministe
  - Valeurs plus hautes = plus créatif
- `max_tokens` (int): Nombre maximum de tokens (défaut: 2000)

### Exemple de configuration personnalisée

```python
optimizer = PromptOptimizer(
    api_key="votre-clé",
    model="gpt-4-turbo",
    temperature=0.5,
    max_tokens=1500
)
```

## 📊 Format des résultats

### optimize_prompt()
```python
{
    'original_prompt': "Prompt d'origine",
    'optimized_prompt': "Prompt amélioré",
    'improvements': ["Amélioration 1", "Amélioration 2"],
    'score': 8.5,
    'suggestions': ["Suggestion 1", "Suggestion 2"]
}
```

### analyze_prompt_quality()
```python
{
    'score': 7.0,
    'strengths': ["Force 1", "Force 2"],
    'weaknesses': ["Faiblesse 1", "Faiblesse 2"],
    'recommendations': ["Recommandation 1", "Recommandation 2"]
}
```

## 🎯 Cas d'usage

1. **Amélioration de chatbots**: Optimisez les prompts système de vos chatbots
2. **Génération de code**: Créez des prompts plus précis pour la génération de code
3. **Documentation**: Générez de meilleurs prompts pour documenter votre code
4. **Formation**: Créez des prompts pédagogiques pour l'apprentissage
5. **Recherche**: Indexez et recherchez des prompts dans une bibliothèque

## 💡 Bonnes pratiques

1. **Soyez spécifique**: Plus votre prompt original est clair, meilleure sera l'optimisation
2. **Définissez l'objectif**: Utilisez le paramètre `objective` pour guider l'optimisation
3. **Ajoutez du contexte**: Le paramètre `context` aide à adapter le prompt à votre cas d'usage
4. **Utilisez des exemples**: Les bons exemples améliorent significativement les résultats
5. **Itérez**: N'hésitez pas à ré-optimiser un prompt déjà optimisé

## 🧪 Tests

Exécutez les exemples pour tester le module:

```bash
python example_prompt_optimizer.py
```

## 📝 Structure du module

```
prompt_optimizer.py          # Module principal
requirements.txt             # Dépendances
example_prompt_optimizer.py  # Exemples d'utilisation
README_PROMPT_OPTIMIZER.md   # Cette documentation
```

## 🔒 Sécurité

- Ne commitez jamais votre clé API dans le code
- Utilisez des variables d'environnement ou un fichier `.env`
- Ajoutez `.env` à votre `.gitignore`

## 🐛 Dépannage

### Erreur: "Une clé API OpenAI est requise"
→ Définissez la variable d'environnement `OPENAI_API_KEY`

### Erreur: "Rate limit exceeded"
→ Vous avez dépassé le quota d'API. Attendez ou augmentez votre limite.

### Erreur: "Invalid API key"
→ Vérifiez que votre clé API est correcte et active.

## 📚 Ressources

- [Documentation LlamaIndex](https://docs.llamaindex.ai/)
- [API OpenAI](https://platform.openai.com/docs/api-reference)
- [Guide des prompts OpenAI](https://platform.openai.com/docs/guides/prompt-engineering)

## 🤝 Contribution

N'hésitez pas à améliorer ce module et à partager vos cas d'usage!

## 📄 Licence

Ce module est fourni "tel quel" pour usage éducatif et professionnel.
