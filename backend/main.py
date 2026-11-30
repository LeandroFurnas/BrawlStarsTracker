from fastapi import FastAPI, HTTPException
from backend.api import get_player, get_battlelog
import requests

app = FastAPI(
    title="Brawl Stars Tracker API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Backend online!"}


@app.get("/health")
def health():
    return {"status": "online"}


@app.get("/player/{player_tag}")
def player(player_tag: str):
    try:
        return get_player(player_tag)

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except requests.exceptions.HTTPError as error:
        print("ERRO HTTP PLAYER:", repr(error), flush=True)

        if error.response is not None:
            print("STATUS:", error.response.status_code, flush=True)
            print("RESPOSTA:", repr(error.response.text), flush=True)

        raise HTTPException(
            status_code=502,
            detail="Erro na comunicação com a Supercell API."
        )

    except requests.exceptions.RequestException as error:
        print("ERRO REQUEST PLAYER:", repr(error), flush=True)
        raise HTTPException(
            status_code=503,
            detail="Não foi possível contactar a Supercell API."
        )

    except RuntimeError as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.get("/player/{player_tag}/battlelog")
def battlelog(player_tag: str):
    try:
        return get_battlelog(player_tag)

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except RuntimeError as error:
        raise HTTPException(status_code=500, detail=str(error))

    except requests.exceptions.HTTPError as error:
        print("ERRO HTTP BATTLELOG:", repr(error), flush=True)

        if error.response is not None:
            print("STATUS:", error.response.status_code, flush=True)
            print("RESPOSTA:", repr(error.response.text), flush=True)

        raise HTTPException(
            status_code=502,
            detail="Erro na comunicação com a Supercell API."
        )

    except requests.exceptions.RequestException as error:
        print("ERRO REQUEST BATTLELOG:", repr(error), flush=True)
        raise HTTPException(
            status_code=503,
            detail="Não foi possível contactar a Supercell API."
        )


@app.get("/player/{player_tag}/brawlers")
def player_brawlers(player_tag: str):
    try:
        player_data = get_player(player_tag)

        return {
            "items": player_data.get("brawlers", [])
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except RuntimeError as error:
        raise HTTPException(status_code=500, detail=str(error))

    except requests.exceptions.HTTPError as error:
        print("ERRO HTTP BRAWLERS:", repr(error), flush=True)

        if error.response is not None:
            print("STATUS:", error.response.status_code, flush=True)
            print("RESPOSTA:", repr(error.response.text), flush=True)

        raise HTTPException(
            status_code=502,
            detail="Erro na comunicação com a Supercell API."
        )

    except requests.exceptions.RequestException as error:
        print("ERRO REQUEST BRAWLERS:", repr(error), flush=True)
        raise HTTPException(
            status_code=503,
            detail="Não foi possível contactar a Supercell API."
        )