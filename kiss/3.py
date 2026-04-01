def format_full_name(first, last, middle=None):
    parts = [p for p in (first, middle, last) if p]
    return " ".join(parts)