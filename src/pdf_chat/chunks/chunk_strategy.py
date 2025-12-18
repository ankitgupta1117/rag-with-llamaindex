from pathlib import Path
from typing import List

from llama_index.readers.file import MarkdownReader
from llama_index.core.node_parser import MarkdownNodeParser
from llama_index.core.schema import Document, Node


class BaseChunkStrategy:
    pass


class SectionChunkStrategy(BaseChunkStrategy):

    def create_chunks(self, file_path: str) -> List[Node]:
        return self._parse_markdown_to_nodes(file_path)

    def _parse_markdown_to_nodes(self, markdown_input: str) -> List[Node]:
        # Parse the document into nodes
        return MarkdownNodeParser().get_nodes_from_documents(MarkdownReader().load_data(markdown_input))
