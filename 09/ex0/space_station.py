from datetime import datetime

from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    # Incoming records use ISO timestamps; the model converts them to datetime.
    record = {
        "station_id": "ISS001", "name": "International Space Station",
        "crew_size": 6, "power_level": 85.5, "oxygen_level": 92.3,
        "last_maintenance": "2024-01-15T10:00:00",
    }
    station = SpaceStation.model_validate(record)
    print("Space Station Data Validation", "=" * 40, sep="\n")
    print("Valid station created:")
    print(f"ID: {station.station_id}\nName: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%\nOxygen: {station.oxygen_level}%")
    status = "Operational" if station.is_operational else "Offline"
    print(f"Status: {status}")

    print("\n" + "=" * 40)
    try:
        SpaceStation.model_validate({**record, "crew_size": 21})
    except ValidationError as error:
        print("Expected validation error:", error.errors()[0]["msg"], sep="\n")


if __name__ == "__main__":
    main()
