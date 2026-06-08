def clean_text(text: str | None) -> str:
    if not text:
        return ""
    return " ".join(text.strip().split())

