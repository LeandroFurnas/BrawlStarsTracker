
from dataclasses import dataclass


@dataclass
class Player:
    name: str
    tag: str
    trophies: int
    highest_trophies: int
    exp_level: int

    @classmethod
    def from_api_data(cls, data):
        return cls(
            name=data.get("name", "Desconhecido"),
            tag=data.get("tag", ""),
            trophies=data.get("trophies", 0),
            highest_trophies=data.get("highestTrophies", 0),
            exp_level=data.get("expLevel", 0)
        )
