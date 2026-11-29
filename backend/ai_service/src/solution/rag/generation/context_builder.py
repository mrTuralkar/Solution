
def build_context(
    documents: list[dict],
) -> str:

    context_parts = []

    for document in documents:

        context = (
            f"Source ID: {document['id']}\n"
            f"Title: {document['title']}\n"
            f"Content: {document['content']}"
        )

        context_parts.append(context)

    return "\n\n".join(context_parts)