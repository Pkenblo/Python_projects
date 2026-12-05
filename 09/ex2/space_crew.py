from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode="after")
    def check_mission(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with M")
        leaders = (Rank.COMMANDER, Rank.CAPTAIN)
        if not any(member.rank in leaders for member in self.crew):
            raise ValueError("Mission must have at least one Commander "
                             "or Captain")
        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members must be active")
        if self.duration_days > 365:
            experienced = sum(member.years_experience >= 5
                              for member in self.crew)
            # Doubling the count avoids rounding down for odd-sized crews.
            if 2 * experienced < len(self.crew):
                raise ValueError("Long missions need at least 50% "
                                 "experienced crew")
        return self


def main() -> None:
    crew = [
        {"member_id": "SC1", "name": "Sarah Connor", "rank": "commander",
         "age": 42, "specialization": "Mission Command",
         "years_experience": 15},
        {"member_id": "JS2", "name": "John Smith", "rank": "lieutenant",
         "age": 32, "specialization": "Navigation", "years_experience": 5},
        {"member_id": "AJ3", "name": "Alice Johnson", "rank": "officer",
         "age": 26, "specialization": "Engineering", "years_experience": 3},
    ]
    record = {
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars", "launch_date": "2024-09-01T10:00:00",
        "duration_days": 900, "budget_millions": 2500.0, "crew": crew,
    }
    mission = SpaceMission.model_validate(record)
    print("Space Mission Crew Validation", "=" * 41, sep="\n")
    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}\nID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for member in mission.crew:
        print(f"- {member.name} ({member.rank.value})"
              f" - {member.specialization}")

    print("\n" + "=" * 41)
    try:
        SpaceMission.model_validate({**record, "crew": crew[1:]})
    except ValidationError as error:
        print("Expected validation error:", error.errors()[0]["msg"], sep="\n")


if __name__ == "__main__":
    main()
