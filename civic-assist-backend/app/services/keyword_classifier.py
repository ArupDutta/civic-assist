from app.config import settings

DEFAULT_CATEGORY = settings.DEFAULT_CATEGORY


CATEGORY_KEYWORDS = {
    "Litter": [
        "garbage",
        "trash",
        "waste",
        "dustbin",
        "dirty",
        "litter"
    ],
    "Road Damage": [
        "road",
        "pothole",
        "broken road",
        "damaged road",
        "crack"
    ],
    "Street Light": [
        "street light",
        "light",
        "lamp",
        "lamp post"
    ],
    "Water Logging": [
        "water",
        "flood",
        "drain",
        "drainage",
        "water logging"
    ]
}


def classify_by_keywords(message: str) -> str:
    """
    Classify the complaint based on simple keyword matching.
    """

    text = message.lower()

    for category, keywords in CATEGORY_KEYWORDS.items():

        for keyword in keywords:

            if keyword in text:
                return category

    return DEFAULT_CATEGORY