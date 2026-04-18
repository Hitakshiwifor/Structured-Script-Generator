import re


def clean_text(text: str) -> str:
    """
    Clean extra whitespace from text.
    """
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_into_sentences(text: str) -> list[str]:
    """
    Split text into sentences using a simple regex rule.
    """
    text = clean_text(text)

    # Split after ., !, or ? followed by spaces
    sentences = re.split(r'(?<=[.!?])\s+', text)

    # Remove empty items
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def chunk_sentences(
    text: str,
    max_words: int = 120,
    overlap_sentences: int = 1
) -> list[str]:
    """
    Group full sentences into chunks based on approximate word count.
    Keeps a small sentence overlap between chunks.
    """
    sentences = split_into_sentences(text)

    chunks = []
    current_chunk = []
    current_word_count = 0

    for sentence in sentences:
        sentence_word_count = len(sentence.split())

        # If adding this sentence would exceed the limit,
        # save current chunk and start a new one
        if current_chunk and current_word_count + sentence_word_count > max_words:
            chunks.append(" ".join(current_chunk))

            # keep overlap sentences from previous chunk
            overlap = current_chunk[-overlap_sentences:] if overlap_sentences > 0 else []
            current_chunk = overlap[:]
            current_word_count = sum(len(s.split()) for s in current_chunk)

        current_chunk.append(sentence)
        current_word_count += sentence_word_count

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks