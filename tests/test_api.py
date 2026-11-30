
from services.brawl_api import get_player, BrawlAPIError
from models.player import Player
from models.brawler import Brawler


player_tag = input("Introduz o Player Tag: ")

try:
    # Consultar jogador
    player_data = get_player(player_tag)

    # Criar objeto Player
    player = Player.from_api_data(player_data)

    print("\n--- DADOS DO JOGADOR ---")
    print("Nome:", player.name)
    print("Tag:", player.tag)
    print("Troféus:", player.trophies)
    print("Recorde:", player.highest_trophies)
    print("Nível:", player.exp_level)

    # Obter os Brawlers
    brawlers_data = player_data.get("brawlers", [])

    brawlers = [
        Brawler.from_api_data(data)
        for data in brawlers_data
    ]

    print("\n--- BRAWLERS ---")
    print("Total de Brawlers:", len(brawlers))

    for brawler in brawlers[:10]:
        print(f"\nNome: {brawler.name}")
        print(f"Poder: {brawler.power}")
        print(f"Rank: {brawler.rank}")
        print(f"Troféus: {brawler.trophies}")
        print(f"Recorde: {brawler.highest_trophies}")

except BrawlAPIError as error:
    print("Erro:", error)
