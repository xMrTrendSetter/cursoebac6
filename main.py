"""Ponto de entrada da API de exemplo."""

import os

from fastapi import FastAPI, HTTPException

from catalogo import POKEMONS, Pokemon

app = FastAPI(title=os.getenv("APP_NAME", "Pokédex API"), version="0.1.0")


@app.get("/")
def index() -> dict[str, str]:
    return {"message": app.title, "docs": "/docs"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "environment": os.getenv("APP_ENV", "development")}


@app.get("/pokemons", response_model=list[Pokemon])
def list_pokemons() -> list[Pokemon]:
    return list(POKEMONS.values())


@app.get("/pokemons/{pokemon_id}", response_model=Pokemon)
def get_pokemon(pokemon_id: int) -> Pokemon:
    pokemon = POKEMONS.get(pokemon_id)
    if pokemon is None:
        raise HTTPException(status_code=404, detail="Pokémon não encontrado")
    return pokemon
