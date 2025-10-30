"""
Module d'optimisation de prompts avec LlamaIndex et OpenAI

Ce module fournit des fonctions pour optimiser des prompts en utilisant
LlamaIndex et l'API OpenAI pour améliorer la qualité des réponses.
"""

import os
from typing import List, Dict, Optional, Any
from llama_index.core import Settings, VectorStoreIndex, Document
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding


class PromptOptimizer:
    """
    Classe pour optimiser les prompts en utilisant LlamaIndex et OpenAI.

    Cette classe permet d'analyser et d'améliorer les prompts en utilisant
    des techniques d'IA pour générer des versions plus efficaces.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "gpt-4",
        temperature: float = 0.7,
        max_tokens: int = 2000
    ):
        """
        Initialise le PromptOptimizer.

        Args:
            api_key: Clé API OpenAI (utilise la variable d'environnement OPENAI_API_KEY si non fournie)
            model: Modèle OpenAI à utiliser (par défaut: gpt-4)
            temperature: Température pour la génération (par défaut: 0.7)
            max_tokens: Nombre maximum de tokens (par défaut: 2000)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("Une clé API OpenAI est requise. Utilisez le paramètre api_key ou définissez OPENAI_API_KEY")

        # Configuration de LlamaIndex avec OpenAI
        self.llm = OpenAI(
            api_key=self.api_key,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens
        )

        # Configuration de l'embedding
        self.embed_model = OpenAIEmbedding(
            api_key=self.api_key,
            model="text-embedding-3-small"
        )

        # Configuration globale de LlamaIndex
        Settings.llm = self.llm
        Settings.embed_model = self.embed_model

    def optimize_prompt(
        self,
        original_prompt: str,
        context: Optional[str] = None,
        objective: Optional[str] = None,
        examples: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Optimise un prompt en générant des améliorations.

        Args:
            original_prompt: Le prompt original à optimiser
            context: Contexte additionnel pour l'optimisation
            objective: L'objectif du prompt (ex: "générer du code", "résumer un texte")
            examples: Exemples de bons prompts similaires

        Returns:
            Dict contenant:
                - optimized_prompt: Le prompt optimisé
                - improvements: Liste des améliorations apportées
                - score: Score de qualité estimé (0-10)
                - suggestions: Suggestions supplémentaires
        """
        # Construction du prompt d'optimisation
        optimization_prompt = self._build_optimization_prompt(
            original_prompt,
            context,
            objective,
            examples
        )

        # Utilisation du LLM pour optimiser
        response = self.llm.complete(optimization_prompt)

        # Analyse de la réponse
        result = self._parse_optimization_response(str(response))
        result["original_prompt"] = original_prompt

        return result

    def batch_optimize(
        self,
        prompts: List[str],
        context: Optional[str] = None,
        objective: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Optimise plusieurs prompts en batch.

        Args:
            prompts: Liste des prompts à optimiser
            context: Contexte commun pour tous les prompts
            objective: Objectif commun pour tous les prompts

        Returns:
            Liste de dictionnaires avec les résultats d'optimisation
        """
        results = []
        for prompt in prompts:
            result = self.optimize_prompt(prompt, context, objective)
            results.append(result)
        return results

    def analyze_prompt_quality(self, prompt: str) -> Dict[str, Any]:
        """
        Analyse la qualité d'un prompt sans le modifier.

        Args:
            prompt: Le prompt à analyser

        Returns:
            Dict contenant:
                - score: Score de qualité (0-10)
                - strengths: Points forts du prompt
                - weaknesses: Points faibles du prompt
                - recommendations: Recommandations d'amélioration
        """
        analysis_prompt = f"""
Analyse ce prompt et évalue sa qualité. Fournis une réponse structurée au format suivant:

SCORE: [0-10]
FORCES:
- [point fort 1]
- [point fort 2]

FAIBLESSES:
- [point faible 1]
- [point faible 2]

RECOMMANDATIONS:
- [recommandation 1]
- [recommandation 2]

PROMPT À ANALYSER:
{prompt}
"""
        response = self.llm.complete(analysis_prompt)
        return self._parse_analysis_response(str(response))

    def create_prompt_index(self, prompts: List[str]) -> VectorStoreIndex:
        """
        Crée un index vectoriel de prompts pour la recherche sémantique.

        Args:
            prompts: Liste de prompts à indexer

        Returns:
            VectorStoreIndex contenant les prompts
        """
        documents = [Document(text=prompt) for prompt in prompts]
        index = VectorStoreIndex.from_documents(documents)
        return index

    def find_similar_prompts(
        self,
        query_prompt: str,
        prompt_index: VectorStoreIndex,
        top_k: int = 5
    ) -> List[str]:
        """
        Trouve des prompts similaires dans un index.

        Args:
            query_prompt: Le prompt de recherche
            prompt_index: L'index de prompts à interroger
            top_k: Nombre de résultats à retourner

        Returns:
            Liste des prompts similaires
        """
        query_engine = prompt_index.as_query_engine(similarity_top_k=top_k)
        response = query_engine.query(query_prompt)

        similar_prompts = []
        if hasattr(response, 'source_nodes'):
            for node in response.source_nodes:
                similar_prompts.append(node.node.text)

        return similar_prompts

    def _build_optimization_prompt(
        self,
        original_prompt: str,
        context: Optional[str],
        objective: Optional[str],
        examples: Optional[List[str]]
    ) -> str:
        """Construit le prompt d'optimisation."""
        parts = [
            "Tu es un expert en optimisation de prompts pour les modèles d'IA.",
            "Ton rôle est d'améliorer les prompts pour les rendre plus clairs, précis et efficaces.",
            "",
            f"PROMPT ORIGINAL:\n{original_prompt}",
            ""
        ]

        if objective:
            parts.extend([
                f"OBJECTIF:\n{objective}",
                ""
            ])

        if context:
            parts.extend([
                f"CONTEXTE:\n{context}",
                ""
            ])

        if examples:
            parts.extend([
                "EXEMPLES DE BONS PROMPTS:",
                *[f"- {ex}" for ex in examples],
                ""
            ])

        parts.extend([
            "Fournis une réponse structurée au format suivant:",
            "",
            "PROMPT OPTIMISÉ:",
            "[ton prompt optimisé ici]",
            "",
            "AMÉLIORATIONS APPORTÉES:",
            "- [amélioration 1]",
            "- [amélioration 2]",
            "",
            "SCORE DE QUALITÉ: [0-10]",
            "",
            "SUGGESTIONS SUPPLÉMENTAIRES:",
            "- [suggestion 1]",
            "- [suggestion 2]"
        ])

        return "\n".join(parts)

    def _parse_optimization_response(self, response: str) -> Dict[str, Any]:
        """Parse la réponse d'optimisation."""
        lines = response.split('\n')
        result = {
            "optimized_prompt": "",
            "improvements": [],
            "score": 0,
            "suggestions": []
        }

        current_section = None

        for line in lines:
            line = line.strip()

            if "PROMPT OPTIMISÉ" in line.upper():
                current_section = "prompt"
                continue
            elif "AMÉLIORATIONS" in line.upper():
                current_section = "improvements"
                continue
            elif "SCORE" in line.upper():
                current_section = "score"
                # Extraire le score
                parts = line.split(':')
                if len(parts) > 1:
                    try:
                        result["score"] = float(parts[-1].strip().split()[0])
                    except (ValueError, IndexError):
                        result["score"] = 0
                continue
            elif "SUGGESTIONS" in line.upper():
                current_section = "suggestions"
                continue

            if line and current_section == "prompt" and not line.startswith('-'):
                result["optimized_prompt"] += line + " "
            elif line.startswith('-') and current_section == "improvements":
                result["improvements"].append(line[1:].strip())
            elif line.startswith('-') and current_section == "suggestions":
                result["suggestions"].append(line[1:].strip())

        result["optimized_prompt"] = result["optimized_prompt"].strip()

        return result

    def _parse_analysis_response(self, response: str) -> Dict[str, Any]:
        """Parse la réponse d'analyse."""
        lines = response.split('\n')
        result = {
            "score": 0,
            "strengths": [],
            "weaknesses": [],
            "recommendations": []
        }

        current_section = None

        for line in lines:
            line = line.strip()

            if "SCORE" in line.upper():
                parts = line.split(':')
                if len(parts) > 1:
                    try:
                        result["score"] = float(parts[-1].strip().split()[0])
                    except (ValueError, IndexError):
                        result["score"] = 0
            elif "FORCES" in line.upper() or "STRENGTHS" in line.upper():
                current_section = "strengths"
                continue
            elif "FAIBLESSES" in line.upper() or "WEAKNESSES" in line.upper():
                current_section = "weaknesses"
                continue
            elif "RECOMMANDATIONS" in line.upper() or "RECOMMENDATIONS" in line.upper():
                current_section = "recommendations"
                continue

            if line.startswith('-'):
                item = line[1:].strip()
                if current_section == "strengths":
                    result["strengths"].append(item)
                elif current_section == "weaknesses":
                    result["weaknesses"].append(item)
                elif current_section == "recommendations":
                    result["recommendations"].append(item)

        return result


def optimize_prompt_simple(
    prompt: str,
    api_key: Optional[str] = None,
    model: str = "gpt-4"
) -> str:
    """
    Fonction simple pour optimiser un prompt rapidement.

    Args:
        prompt: Le prompt à optimiser
        api_key: Clé API OpenAI (optionnel)
        model: Modèle à utiliser (par défaut: gpt-4)

    Returns:
        Le prompt optimisé
    """
    optimizer = PromptOptimizer(api_key=api_key, model=model)
    result = optimizer.optimize_prompt(prompt)
    return result["optimized_prompt"]


# Exemple d'utilisation
if __name__ == "__main__":
    # Configuration de la clé API (à remplacer ou définir comme variable d'environnement)
    # os.environ["OPENAI_API_KEY"] = "votre-clé-api"

    # Exemple 1: Optimisation simple
    optimizer = PromptOptimizer()

    original = "Écris-moi quelque chose sur Python"
    result = optimizer.optimize_prompt(
        original_prompt=original,
        objective="Générer un tutoriel éducatif",
        context="Pour des débutants en programmation"
    )

    print("=== OPTIMISATION DE PROMPT ===")
    print(f"\nPrompt original: {result['original_prompt']}")
    print(f"\nPrompt optimisé: {result['optimized_prompt']}")
    print(f"\nScore: {result['score']}/10")
    print(f"\nAméliorations:")
    for imp in result['improvements']:
        print(f"  - {imp}")

    # Exemple 2: Analyse de qualité
    print("\n\n=== ANALYSE DE QUALITÉ ===")
    analysis = optimizer.analyze_prompt_quality(original)
    print(f"\nScore: {analysis['score']}/10")
    print(f"\nForces:")
    for strength in analysis['strengths']:
        print(f"  - {strength}")
    print(f"\nFaiblesses:")
    for weakness in analysis['weaknesses']:
        print(f"  - {weakness}")
