
import re


def clean_text(text: str) -> str:
    """
    Clean extracted document text while preserving paragraph breaks.
    """

    # Replace multiple spaces or tabs with a single space
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces at the beginning of lines
    text = re.sub(r"(?m)^ +", "", text)

    # Replace 3 or more consecutive newlines with 2
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove unnecessary whitespace at the beginning and end
    text = text.strip()

    return text
