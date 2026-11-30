
import requests
from services.api_config import API_BASE_URL, API_TOKEN


def get_player(player_tag: str):
    if not API_TOKEN:
        raise RuntimeError("API Key não configurada.")

    tag = player_tag.strip().lstrip("#")

    if not tag.isalnum():
        raise ValueError("Tag de jogador inválida.")

    url = f"{API_BASE_URL}/players/%23{tag}"

    headers = {
        "Authorization": f"Bearer {API_TOKEN}"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    response.raise_for_status()

    return response.json()


def get_battlelog(player_tag: str):
    if not API_TOKEN:
        raise RuntimeError("API Key não configurada.")

    tag = player_tag.strip().lstrip("#")

    if not tag.isalnum():
        raise ValueError("Tag de jogador inválida.")

    url = f"{API_BASE_URL}/players/%23{tag}/battlelog"

    headers = {
        "Authorization": f"Bearer {API_TOKEN}"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    if response.status_code != 200:
        print("ERRO BATTLELOG:", response.status_code)
        print("RESPOSTA API:", response.text)

    response.raise_for_status()

    return response.json()  