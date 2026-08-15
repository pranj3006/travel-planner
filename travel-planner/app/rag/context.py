from langchain_core.documents import Document


def build_context(documents: list[Document]) -> str:
    """Convert retrieved LangChain Documents into prompt context."""

    if not documents:
        return ""

    context_parts = []

    for index, document in enumerate(documents, start=1):
        context_parts.append(f"[Document {index}]\n" f"{document.page_content}")
    print("context_parts", context_parts)
    return "\n\n".join(context_parts)
