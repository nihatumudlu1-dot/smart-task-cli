def validate_title(title: str) -> str:
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Tapşırıq başlığı boş ola bilməz.")
    if len(cleaned) > 120:
        raise ValueError("Tapşırıq başlığı 120 simvoldan uzun ola bilməz.")
    return cleaned
