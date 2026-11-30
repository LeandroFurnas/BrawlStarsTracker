
import requests
from urllib.parse import quote

from services.api_config import API_BASE_URL, API_TOKEN


class BrawlAPIError(Exception):
    """Erro personalizado da comunicação com a API."""
    pass


def get_player(player_tag):

    if not API_TOKEN:
        raise BrawlAPIError("A chave da API não está configurada.")

    player_tag = player_tag.strip().upper()

    if not player_tag:
        raise BrawlAPIError("O Player Tag não pode estar vazio.")

    if player_tag.startswith("#"):
        player_tag = player_tag[1:]

    if not player_tag.isalnum():
        raise BrawlAPIError("O Player Tag contém caracteres inválidos.")

    encoded_tag = quote("#" + player_tag, safe="")

    url = f"{API_BASE_URL}/players/{encoded_tag}"

    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Accept": "application/json"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        if response.status_code == 403:
            raise BrawlAPIError("Acesso recusado. Verifica a chave e o IP autorizado.")

        if response.status_code == 404:
            raise BrawlAPIError("Jogador não encontrado.")

        if response.status_code == 429:
            raise BrawlAPIError("Limite de pedidos atingido.")

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        raise BrawlAPIError("A ligação demorou demasiado tempo.")

    except requests.exceptions.ConnectionError:
        raise BrawlAPIError("Não foi possível ligar à API.")

    except requests.exceptions.HTTPError:
        raise BrawlAPIError("Erro na resposta da API.")


def get_battlelog(player_tag):

    if not API_TOKEN:
        raise BrawlAPIError("A chave da API não está configurada.")

    player_tag = player_tag.strip().upper()

    if not player_tag:
        raise BrawlAPIError("O Player Tag não pode estar vazio.")

    if player_tag.startswith("#"):
        player_tag = player_tag[1:]

    if not player_tag.isalnum():
        raise BrawlAPIError("O Player Tag contém caracteres inválidos.")

    encoded_tag = quote("#" + player_tag, safe="")

    url = f"{API_BASE_URL}/players/{encoded_tag}/battlelog"

    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Accept": "application/json"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        if response.status_code == 403:
            raise BrawlAPIError("Acesso recusado. Verifica a chave e o IP autorizado.")

        if response.status_code == 404:
            raise BrawlAPIError("Histórico não encontrado.")

        if response.status_code == 429:
            raise BrawlAPIError("Limite de pedidos atingido.")

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        raise BrawlAPIError("A ligação demorou demasiado tempo.")

    except requests.exceptions.ConnectionError:
        raise BrawlAPIError("Não foi possível ligar à API.")

    except requests.exceptions.HTTPError:
        raise BrawlAPIError("Erro na resposta da API.")
