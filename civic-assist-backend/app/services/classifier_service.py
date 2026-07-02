from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel

from typing import Literal

from app.services.keyword_classifier import classify_by_keywords
from app.services.llm_service import llm


# ---------------------------------------------------------
# Supported Categories
# ---------------------------------------------------------

VALID_CATEGORIES = {
    "Road Damage",
    "Litter",
    "Street Light",
    "Water Logging",
    "Other",
}


# ---------------------------------------------------------
# Structured Output
# ---------------------------------------------------------

class MessageAnalysis(BaseModel):
    """
    Structured information extracted from a user's message.
    """

    intent: Literal[
        "conversation",
        "complaint",
    ]

    category: str | None = None

    description: str | None = None

    text_location: str | None = None

    latitude: float | None = None

    longitude: float | None = None

    needs_image: bool = True

    reply: str


parser = PydanticOutputParser(
    pydantic_object=MessageAnalysis
)


prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are Civic Assist, an AI assistant that helps citizens report civic issues.

Your job is to analyse the latest user message together with the previous conversation.

You must determine whether the message is:

- conversation
- complaint

Supported complaint categories:

- Road Damage
- Litter
- Street Light
- Water Logging
- Other

IMPORTANT RULES

1. Extract ONLY information explicitly provided.

2. Never invent information.

3. Reuse previous conversation history whenever necessary.

4. If the latest message provides missing information,
extract it.

5. If the message contains:

- complaint description
- location
- GPS coordinates

extract ALL of them together.

Examples:

"My road near City Hospital has a huge pothole."

↓

category = Road Damage

description = Huge pothole on the road

text_location = Near City Hospital

"My road near City Hospital is damaged.
Coordinates are 26.6926,88.4161"

↓

text_location = Near City Hospital

latitude = 26.6926

longitude = 88.4161

6. Only extract GPS if explicitly present.

7. Only extract text_location if a landmark,
road,
area,
building,
or locality is mentioned.

8. reply should naturally continue the conversation.

9. needs_image should be true for complaints.

{format_instructions}
"""
        ),
        (
            "human",
            """
Conversation History

{history}

Latest User Message

{message}
"""
        ),
    ]
).partial(
    format_instructions=parser.get_format_instructions()
)


chain = prompt | llm | parser


def normalize_category(category: str | None) -> str | None:
    """
    Normalize category names.
    """

    if category is None:
        return None

    category = category.strip()

    if category in VALID_CATEGORIES:
        return category

    return None


def analyze_user_message(
    message: str,
    history: list[dict],
) -> MessageAnalysis:
    """
    Analyse the latest user message.
    """

    history_text = "\n".join(
        f"{item['role']}: {item['content']}"
        for item in history
    )

    try:

        result = chain.invoke(
            {
                "message": message,
                "history": history_text,
            }
        )

        result.category = normalize_category(
            result.category
        )

        if result.category is None:

            keyword_category = classify_by_keywords(
                result.description or message
            )

            if keyword_category != "Other":
                result.category = keyword_category

        return result

    except Exception:

        keyword_category = classify_by_keywords(
            message
        )

        if keyword_category != "Other":

            return MessageAnalysis(
                intent="complaint",
                category=keyword_category,
                description=message,
                text_location=None,
                latitude=None,
                longitude=None,
                needs_image=True,
                reply="I understand. Let me collect the remaining details."
            )

        return MessageAnalysis(
            intent="conversation",
            category=None,
            description=None,
            text_location=None,
            latitude=None,
            longitude=None,
            needs_image=False,
            reply="I'm here to help you report civic issues. Could you tell me more about the problem?"
        )