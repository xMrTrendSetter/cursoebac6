"""Catálogo local da API, independente da Pokédex de terminal."""

from pydantic import BaseModel


class Pokemon(BaseModel):
    id: int
    name: str
    types: list[str]


POKEMONS = {
    1: Pokemon(id=1, name="Bulbasaur", types=["grass", "poison"]),
    4: Pokemon(id=4, name="Charmander", types=["fire"]),
    7: Pokemon(id=7, name="Squirtle", types=["water"]),
}
