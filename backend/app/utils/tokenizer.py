import tiktoken
from typing import List


def get_tokenizer(model: str = "gpt-4"):
    try:
        return tiktoken.encoding_for_model(model)
    except KeyError:
        return tiktoken.get_encoding("cl100k_base")


def count_tokens(text: str, model: str = "gpt-4") -> int:
    encoding = get_tokenizer(model)
    return len(encoding.encode(text))


def chunk_text_by_tokens(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 80,
    model: str = "gpt-4"
) -> List[str]:
    encoding = get_tokenizer(model)
    tokens = encoding.encode(text)
    chunks = []
    
    start = 0
    while start < len(tokens):
        end = start + chunk_size
        chunk_tokens = tokens[start:end]
        chunk_text = encoding.decode(chunk_tokens)
        chunks.append(chunk_text)
        start = end - chunk_overlap
    
    return chunks
