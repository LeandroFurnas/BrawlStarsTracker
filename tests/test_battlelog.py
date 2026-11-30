
from services.brawl_api import get_battlelog, BrawlAPIError
from models.battle import Battle


player_tag = input("Introduz o Player Tag: ")

try:
    # Consultar histórico
    battle_data = get_battlelog(player_tag)

    # Converter os resultados em objetos Battle
    battles = [
        Battle.from_api_data(item)
        for item in battle_data.get("items", [])
    ]

    print("\n--- HISTÓRICO DE BATALHAS ---")
    print("Total de partidas:", len(battles))

    for battle in battles:

        print("\n-------------------------")
        print("Modo:", battle.mode)
        print("Mapa:", battle.map_name)
        print("Tipo:", battle.battle_type)
        print("Resultado:", battle.result)
        print("Alteração de troféus:", battle.trophy_change)
        print("Duração:", battle.duration, "segundos")

except BrawlAPIError as error:
    print("Erro:", error)
