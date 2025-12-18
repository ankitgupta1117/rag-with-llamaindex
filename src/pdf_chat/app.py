import os
from pathlib import Path
from typing import List

from pdf_chat.chunks import SectionChunkStrategy
from pdf_chat.config import Paths
from llama_index.core.schema import Node


def get_section_chunks(md_path: Path) -> List[Node]:

    # Create and return chunks
    return SectionChunkStrategy().create_chunks(str(md_path))


def main():
    """Main entry point for the script."""
    # Get the path to the PDF file
    md_file = "2504.19754v1"
    md_path = Paths.get_markdown_dir() / md_file / f"{md_file}.md"
    
    if not md_path.exists():
        print(f"Error: MD file not found at {md_path}")
        print(f"Please ensure the MD file exists in the directory: {Paths.get_markdown_dir()}")
        return
    
    # Process the PDF and print results
    chunks = get_section_chunks(md_path)
    for i, node in enumerate(chunks, 1):
        print(f"\n--- Chunk {i} ---")
        print(node.get_content())
    #
    print(f"\nProcessed {len(chunks)} chunks from {md_file}")

if __name__ == '__main__':
    main()