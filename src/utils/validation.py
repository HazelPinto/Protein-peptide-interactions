def check_duplicates(items: list[str]) -> list[str]:
    seen = set()
    dup = set()
    for item in items:
        if item in seen:
            dup.add(item)
        seen.add(item)
    return sorted(dup)

def missing_items(expected: list[str], existing: list[str]) -> list[str]:
    existing_set = set(existing)
    return [item for item in expected if item not in existing_set]
