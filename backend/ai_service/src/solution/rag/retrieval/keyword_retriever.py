
import re

from solution.rag.sample_knowledge import (
    get_documents,
)

STOP_WORDS = {
    "a", "an", "the", "is", "are",
    "do", "does", "did", "i", "my",
    "me", "you", "your", "of", "to",
    "in", "on", "for", "and", "or",
    "how", "what", "can", "many",
    "much", "get", "we", "our",
    "must", "be", "within", "per",
    "have", "has", "should",
}

def tokenize(text: str) -> set[str]:

    words = re.findall(
        r"\b\w+\b",
        text.lower(),
    )

    return {
        word
        for word in words
        if word not in STOP_WORDS
    }

def calculate_score(
    question: str,
    document: dict,
) -> int:

    question_words = tokenize(question)

    document_text = (
        document["title"]
        + " "
        + document["content"]
    )

    document_words = tokenize(document_text)

    matching_words = (
        question_words & document_words
    )

    return len(matching_words)

def retrieve_documents(
    question: str,
    top_k: int = 3,
) -> list[dict]:

    documents = get_documents()

    results = []

    for document in documents:

        score = calculate_score(
            question,
            document,
        )

        if score > 0:

            results.append({
                **document,
                "score": score,
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True,
    )

    return results[:top_k]