def rank_content_ids(content_ids: list[str], preferred_topic: str | None = None) -> list[str]:
    if preferred_topic is None:
        return content_ids
    return sorted(content_ids, key=lambda item: 0 if preferred_topic in item else 1)
