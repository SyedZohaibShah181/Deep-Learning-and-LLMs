# Name: Syed Zohaib Shah    Roll no: PSEB-2026-010729    Date: 2026-12-11
from typing import Literal
from pydantic import BaseModel, Field, ValidationError
from replies import PROMPT_A, PROMPT_B


class Ticket(BaseModel):
    category: Literal["billing", "delivery", "other"]
    priority: Literal["low", "medium", "high"]
    summary: str = Field(min_length=1)


EXPECTED = ["delivery", "billing", "other", "other", "other"]

for name, replies in [("Prompt A", PROMPT_A), ("Prompt B", PROMPT_B)]:
    valid = correct = 0
    for number, (reply, expected) in enumerate(zip(replies, EXPECTED), 1):
        try:
            ticket = Ticket.model_validate_json(reply.strip())
        except ValidationError:
            print(f"{name}, ticket {number}: invalid reply")
            continue
        valid += 1
        if ticket.category == expected:
            correct += 1
        else:
            print(f"{name}, ticket {number}: wrong category")
    print(f"{name}: {valid}/5 valid, {correct}/5 correct")
