CONTROVERSY_WORDS = [
    "overrated",
    "misunderstood",
    "mistake",
    "problem",
    "flawed",
    "bad idea",
    "wrong",
    "myth",
    "debate",
    "misuse"
]


def rule_score(title):
    score = 0
    title_lower = title.lower()
    for word in CONTROVERSY_WORDS:
        if word in title_lower:
            score += 2
    return min(score, 10)