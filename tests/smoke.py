"""Verificação HTTP de uma API em execução, usando apenas a biblioteca padrão."""

import argparse
import json
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


def request(base_url, path, expected_status=200):
    try:
        response = urlopen(base_url + path, timeout=3)
    except HTTPError as error:
        response = error
    with response:
        if response.status != expected_status:
            raise AssertionError(f"{path}: HTTP {response.status}, esperado {expected_status}")
        return response.read()


def wait_for_name(base_url, expected_name):
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        try:
            pokemon = json.loads(request(base_url, "/pokemons/4"))
            if pokemon["name"] == expected_name:
                return
        except (URLError, TimeoutError, ConnectionError):
            pass
        time.sleep(0.5)
    raise AssertionError(f"O recarregamento não retornou {expected_name!r} em 30 segundos")


def check_reload(base_url):
    source = Path(__file__).resolve().parents[1] / "catalogo.py"
    original = source.read_bytes()
    updated = original.replace(b'name="Charmander"', b'name="CharmanderReload"')
    if updated == original:
        raise AssertionError("O catálogo não contém o nome esperado para o teste")
    try:
        source.write_bytes(updated)
        wait_for_name(base_url, "CharmanderReload")
    finally:
        source.write_bytes(original)
    wait_for_name(base_url, "Charmander")
    print("OK: volume e recarregamento automático, incluindo restauração do catálogo")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--check-reload", action="store_true")
    args = parser.parse_args()
    base_url = args.base_url.rstrip("/")

    assert json.loads(request(base_url, "/"))["docs"] == "/docs"
    assert json.loads(request(base_url, "/health"))["status"] == "ok"
    assert len(json.loads(request(base_url, "/pokemons"))) == 3
    assert json.loads(request(base_url, "/pokemons/4"))["name"] == "Charmander"
    request(base_url, "/docs")
    request(base_url, "/pokemons/999", expected_status=404)
    request(base_url, "/pokemons/invalid", expected_status=422)
    print("OK: endpoints HTTP, documentação e respostas de erro")
    if args.check_reload:
        check_reload(base_url)


if __name__ == "__main__":
    main()
