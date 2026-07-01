from catalog_loader import load_catalog

catalog = load_catalog()


def calculate_score(query_words, assessment):

    score = 0

    name = assessment.get("name", "").lower()
    description = assessment.get("description", "").lower()

    keys = " ".join(assessment.get("keys", [])).lower()

    job_levels = " ".join(assessment.get("job_levels", [])).lower()

    searchable = (
        name
        + " "
        + description
        + " "
        + keys
        + " "
        + job_levels
    )

    for word in query_words:

        if len(word) < 3:
            continue

        # Highest priority
        if word in name:
            score += 8

        # Skills
        if word in keys:
            score += 6

        # Job level
        if word in job_levels:
            score += 5

        # Description
        if word in description:
            score += 3

        # Anywhere
        elif word in searchable:
            score += 1

    return score


def search_catalog(query, top_k=5):

    query_words = query.lower().split()

    scored = []

    for assessment in catalog:

        score = calculate_score(query_words, assessment)

        if score > 0:
            scored.append((score, assessment))

    scored.sort(key=lambda x: x[0], reverse=True)

    return [item[1] for item in scored[:top_k]]