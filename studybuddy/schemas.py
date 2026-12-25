from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")

class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]

