
import re


def clean_text(text):
    """
    Clean extracted resume or job description text.
    """

    text = text.lower()

    # Replace line breaks and tabs with spaces
    text = re.sub(r"\s+", " ", text)

    # Replace punctuation with spaces to preserve word boundaries
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text
