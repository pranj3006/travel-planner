from langchain_text_splitters import RecursiveCharacterTextSplitter


class Chunkers:
    """Chunk travel documents."""

    def __init__(
        self,
    ):
        self.chunk_size = 500
        self.chunk_overlap = 50

    def chunk_documents(self, documents):
        """Chunk travel documents."""

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
        )
        return splitter.split_documents(documents)
