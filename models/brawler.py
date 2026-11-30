
from dataclasses import dataclass


@dataclass
class Brawler:
    id: int
    name: str
    power: int
    rank: int
    trophies: int
    highest_trophies: int

    @classmethod
    def from_api_data(cls, data):
        return cls(
            id=data.get("id", 0),
            name=data.get("name", "Desconhecido"),
            power=data.get("power", 0),
            rank=data.get("rank", 0),
            trophies=data.get("trophies", 0),
            highest_trophies=data.get("highestTrophies", 0)
        )
