from pathlib import Path

from langchain_community.document_loaders import DirectoryLoader, TextLoader


class Loaders:
    """Placeholder for document loading."""

    def __init__(
        self,
    ):
        self.directory = Path("data/travel_knowledge")

    def load_travel_documents(self):
        """Load travel documents from the specified directory."""

        loader = DirectoryLoader(
            str(self.directory),
            glob="**/*.md",
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"},
        )

        return loader.load()
