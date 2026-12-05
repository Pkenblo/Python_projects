from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0, le=10)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    # Check evidence after individual fields have valid types and ranges.
    @model_validator(mode="after")
    def check_report(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with AC")
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC
                and self.witness_count < 3):
            raise ValueError("Telepathic contact requires at least "
                             "3 witnesses")
        message = (self.message_received or "").strip()
        if self.signal_strength > 7 and not message:
            raise ValueError("Strong signals must include a received message")
        return self


def main() -> None:
    record = {
        "contact_id": "AC_2024_001", "timestamp": "2024-04-04T20:30:00",
        "contact_type": "radio", "location": "Area 51, Nevada",
        "signal_strength": 8.5, "duration_minutes": 45, "witness_count": 5,
        "message_received": "Greetings from Zeta Reticuli",
    }
    contact = AlienContact.model_validate(record)
    print("Alien Contact Log Validation", "=" * 38, sep="\n")
    print("Valid contact report:")
    print(f"ID: {contact.contact_id}\nType: {contact.contact_type.value}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    print(f"Message: {contact.message_received!r}")

    print("\n" + "=" * 38)
    try:
        AlienContact.model_validate({**record, "contact_type": "telepathic",
                                     "witness_count": 2})
    except ValidationError as error:
        print("Expected validation error:", error.errors()[0]["msg"], sep="\n")


if __name__ == "__main__":
    main()
