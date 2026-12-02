from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_experimental.text_splitter import SemanticChunker

from dotenv import load_dotenv

load_dotenv(override=True)


def read_markdown(markdown_file: str) -> str:
    """
    Read markdown content.

    Args:
        markdown_file: Markdown file path.

    Returns:
        Markdown content.
    """
    return Path(markdown_file).read_text(encoding="utf-8")


MAX_CHARS = 6000  # about 1,500 to 3,000 tokens for financial text
MIN_CHARS = 200


def chunk_markdown(
        markdown_file: str,
        embeddings
) -> list[Document]:
    """
    Generate semantic chunks from markdown.

    Args:
        markdown_file: Markdown file path.
        embeddings: Azure OpenAI embedding model.

    Returns:
        List of semantic chunks.
    """
    markdown_content = read_markdown(markdown_file)

    splitter = SemanticChunker(
        embeddings=embeddings,
        breakpoint_threshold_type="percentile"
    )

    semantic_docs = splitter.create_documents([markdown_content])

    size_cap = RecursiveCharacterTextSplitter(
        chunk_size=MAX_CHARS,
        chunk_overlap=300,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    capped = size_cap.split_documents(semantic_docs)

    # drop fragments too small to be useful for retrieval
    return [d for d in capped if len(d.page_content.strip()) >= MIN_CHARS]

    # return splitter.create_documents([markdown_content])


if __name__ == "__main__":
    import os
    from langchain_openai import AzureOpenAIEmbeddings, OpenAIEmbeddings

    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    api_version = os.getenv("AZURE_OPENAI_API_EMBEDDING_VERSION", "2024-10-21")
    embedding_model = os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT")

    print(f"OpenAI Embedding Model: {embedding_model}")
    print(f"OpenAI Embedding Model: {endpoint}")
    print(f"OpenAI Embedding Model: {api_version}")

    if not endpoint or not api_key:
        raise RuntimeError(
            "Missing Azure OpenAI credentials. Set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY in .env."
        )

    embeddings = AzureOpenAIEmbeddings(
        model=embedding_model,
        azure_endpoint=endpoint,
        api_key=api_key,
        api_version=api_version,
        check_embedding_ctx_length=False,
        chunk_size=32,  # 32 texts per request instead of 1000
        max_retries=6,  # SDK retries dropped connections with backoff
        timeout=60,
    )

    # embeddings = OpenAIEmbeddings(
    #     model=embedding_model,
    #     base_url="https://foundaryhasws.openai.azure.com/openai/v1",
    #     api_key=api_key,
    #     # api_version=api_version,
    #     check_embedding_ctx_length=False
    # )

    markdown_file = "../data/markdown/2024_Apple.md"

    chunks = chunk_markdown(
        markdown_file=markdown_file,
        embeddings=embeddings
    )

    print(f"Generated {len(chunks)} chunks\n")

    for index, chunk in enumerate(chunks[:3]):
        print("=" * 80)
        print(f"Chunk {index + 1}")
        print("=" * 80)
        print(chunk.page_content[:1000])
        print()
