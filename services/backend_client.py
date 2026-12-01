
import json
import ssl
import certifi
from urllib.request import urlopen

BACKEND_URL = "https://brawlstarstracker.onrender.com"

SSL_CONTEXT = ssl.create_default_context(
    cafile=certifi.where()
)


def make_request(url):
    with urlopen(
        url,
        timeout=15,
        context=SSL_CONTEXT
    ) as response:
        return json.loads(response.read().decode("utf-8"))


def get_player(player_tag):
    tag = player_tag.strip().lstrip("#")
    url = f"{BACKEND_URL}/player/{tag}"
    return make_request(url)


def get_battlelog(player_tag):
    tag = player_tag.strip().lstrip("#")
    url = f"{BACKEND_URL}/player/{tag}/battlelog"
    return make_request(url)


def get_brawlers(player_tag):
    tag = player_tag.strip().lstrip("#")
    url = f"{BACKEND_URL}/player/{tag}/brawlers"
    return make_request(url)
