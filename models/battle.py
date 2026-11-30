
from dataclasses import dataclass
from typing import Optional


@dataclass
class Battle:
    battle_time: str
    mode: str
    map_name: str
    battle_type: str
    result: str
    trophy_change: Optional[int]
    duration: Optional[int]
    rank: Optional[int]

    @classmethod
    def from_api_data(cls, data):

        battle = data.get("battle", {})
        event = data.get("event", {})

        # Obter o resultado ou a posição
        result = battle.get("result")
        rank = battle.get("rank")

        if result:
            result = str(result).capitalize()

        elif rank is not None:
            result = f"{rank}.º lugar"

        else:
            result = "Não disponível"

        return cls(
            battle_time=data.get("battleTime", ""),
            mode=event.get("mode", "Desconhecido"),
            map_name=event.get("map", "Desconhecido"),
            battle_type=battle.get("type", "Desconhecido"),
            result=result,
            trophy_change=battle.get("trophyChange"),
            duration=battle.get("duration"),
            rank=rank
        )
