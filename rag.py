"""FinanceAI - Retrieval Augmented Generation (RAG)"""

from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Knowledge folder location
KB_DIR = Path(__file__).resolve().parent.parent / "knowledge"


def load_knowledge():
    """Load financial knowledge from Markdown files."""

    documents = []

    if not KB_DIR.exists():
        return documents

    for file_path in sorted(KB_DIR.glob("*.md")):

        try:
            content = file_path.read_text(encoding="utf-8").strip()

            if not content:
                continue

            # Split content using Markdown headings
            sections = content.split("\n## ")

            for section in sections:

                section = section.strip()

                if section:
                    documents.append({
                        "content": section,
                        "source": file_path.name
                    })

        except Exception as error:
            print(f"Error reading {file_path.name}: {error}")

    return documents


def search_knowledge(query: str, top_k: int = 5) -> list[dict]:
    """
    Search financial knowledge using TF-IDF
    and cosine similarity.
    """

    if not query or not query.strip():
        return []

    documents = load_knowledge()

    if not documents:
        return []

    texts = [item["content"] for item in documents]

    try:
        vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            stop_words="english"
        )

        document_matrix = vectorizer.fit_transform(texts)

        query_vector = vectorizer.transform([query])

        scores = cosine_similarity(
            query_vector,
            document_matrix
        ).flatten()

        ranked_indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:

            if scores[index] > 0:

                results.append({
                    "content": documents[index]["content"],
                    "source": documents[index]["source"],
                    "score": float(scores[index])
                })

        return results

    except ValueError:
        return []

    except Exception as error:
        print(f"Knowledge search error: {error}")
        return []