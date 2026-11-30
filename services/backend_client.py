
import requests

BACKEND_URL = "https://brawlstarstracker.onrender.com"


def get_player(player_tag):
    url = f"{BACKEND_URL}/player/{player_tag.strip().lstrip('#')}"

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    return response.json()


def get_battlelog(player_tag):
    url = (
        f"{BACKEND_URL}/player/"
        f"{player_tag.strip().lstrip('#')}/battlelog"
    )

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    return response.json()


def get_brawlers(player_tag):
    url = (
        f"{BACKEND_URL}/player/"
        f"{player_tag.strip().lstrip('#')}/brawlers"
    )

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    return response.json()
