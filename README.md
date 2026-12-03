# Pokédex API — FastAPI, Docker e Poetry

Projeto do exercício de containerização da EBAC. A API consulta três Pokémon de
um catálogo local, sem banco de dados, credenciais ou serviços externos.

## Pré-requisitos

- Git para clonar o repositório.
- Docker Engine com Docker Compose ou Docker Desktop, iniciado e configurado
  para containers Linux.
- Internet para baixar a imagem Python, o Poetry e as dependências no primeiro build.

Não é necessário instalar Python ou Poetry na máquina host nem criar um `.env`.

## Clonar e executar

1. Clone o repositório usando a URL da sua entrega no GitHub e entre na pasta:

   ```sh
   git clone https://github.com/xMrTrendSetter/cursoebac6.git
   cd cursoebac6
   ```

2. Construa a imagem e inicie a API:

   ```sh
   docker compose up --build -d
   ```

   Caso sua instalação use o comando com hífen, o equivalente solicitado no
   exercício é:

   ```sh
   docker-compose up --build -d
   ```

3. Aguarde o serviço iniciar e abra:

   - Documentação interativa: http://localhost:8000/docs
   - Saúde do serviço: http://localhost:8000/health
   - Catálogo: http://localhost:8000/pokemons
   - Pokémon por ID: http://localhost:8000/pokemons/4

   O endpoint `/health` retorna:

   ```json
   {"status": "ok", "environment": "development"}
   ```

4. Consulte o estado e os logs:

   ```sh
   docker compose ps
   docker compose logs -f api
   ```

   O serviço deve ficar `healthy` após a verificação de saúde. Use `Ctrl+C`
   para sair dos logs; o container continuará rodando.

5. Para parar e remover os containers e a rede do projeto:

   ```sh
   docker compose down
   ```

   Com a versão que usa hífen:

   ```sh
   docker-compose down
   ```

## Desenvolvimento e configuração

O volume `.:/app` sincroniza a pasta local com o container. Altere `main.py` ou
`catalogo.py` e salve: o Uvicorn reiniciará automaticamente. O polling do
Watchfiles ajuda a detectar alterações em volumes do Docker Desktop.
As dependências ficam em `/opt/venv`, fora do volume, e continuam disponíveis.

O Compose fornece estas variáveis por padrão:

| Variável | Padrão | Efeito |
| --- | --- | --- |
| `APP_NAME` | `Pokédex API` | Título da documentação e mensagem em `/` |
| `APP_ENV` | `development` | Ambiente informado por `/health` |
| `HOST_PORT` | `8000` | Porta publicada na máquina host |
| `WATCHFILES_FORCE_POLLING` | `true` | Detecção de alterações no volume |

Para personalizar, opcionalmente copie `.env.example` para `.env` e altere os
valores antes de executar `docker compose up --build -d`. Por exemplo,
`HOST_PORT=8001` permite usar http://localhost:8001 quando a porta 8000 estiver
ocupada. A porta interna permanece 8000. `APP_ENV` é informativa; o Compose
sempre inicia o servidor com recarregamento para desenvolvimento.

O `Dockerfile` usa Python 3.12 e instala Poetry 2.4.1 em `/opt/poetry`. O Poetry
instala as dependências de execução a partir de `pyproject.toml` e `poetry.lock`
no ambiente `/opt/venv`. Os arquivos de dependências são copiados antes do código
para permitir o reaproveitamento do cache de build. O comando padrão da imagem
inicia o Uvicorn sem recarregamento; o Compose sobrescreve esse comando.

## Validar o fluxo do zero

Em uma máquina com Docker disponível, execute na pasta do projeto:

```sh
docker compose down --remove-orphans
docker compose config
docker compose build --no-cache
docker compose up -d --wait
```

Abra `/health`, `/docs` e `/pokemons/4` nos endereços acima. Consulte também
`/pokemons/999`: deve responder HTTP 404. Altere o nome de um Pokémon em
`catalogo.py`, salve e consulte novamente para verificar o recarregamento.
Depois restaure o nome e execute `docker compose down`.

Em instalações antigas sem `--wait`, use `docker-compose up -d` e acompanhe
`docker-compose ps` até o serviço ficar saudável.

## Testes automatizados da aplicação

Para rodar os testes dentro de um container temporário com as dependências de
desenvolvimento:

```sh
docker compose run --rm --no-deps api sh -c "poetry install --no-root --no-ansi && python -m unittest discover -s tests -v"
```

Os testes verificam a página inicial, as variáveis de ambiente, o catálogo,
a consulta por ID e as respostas 404 e 422.

Com o serviço em execução, também é possível testar as rotas por HTTP e o
recarregamento do código pelo volume:

```sh
docker compose exec api python tests/smoke.py --check-reload
```

O teste altera temporariamente `catalogo.py` e restaura o conteúdo original.
Execute-o sem editar o catálogo ao mesmo tempo.

## Validação no GitHub, sem Docker local

O workflow `.github/workflows/ci.yml` é executado a cada envio de código e em
pull requests. Ele constrói a imagem sem cache, valida o lock do Poetry,
executa os testes, inicia o Compose, verifica as rotas HTTP e o recarregamento
pelo volume e encerra os containers. Isso permite validar a entrega em um
servidor Linux do GitHub sem instalar Docker no seu computador.

Depois de publicar, abra a aba **Actions** do repositório e acompanhe
**Validar API e containers**. A cada alteração, confirme que a nova execução
terminou com sucesso. Também é possível iniciá-la manualmente
pelo botão **Run workflow**.

Como alternativa opcional, com Python de 3.12 a 3.14 e Poetry 2.4.1 instalados:

```sh
poetry install --no-root
poetry run python -m unittest discover -s tests -v
poetry run uvicorn main:app --reload
```

Ao alterar dependências, execute `poetry lock` e inclua o `poetry.lock`
atualizado no repositório; em seguida reconstrua a imagem.

## Estado da validação

O `poetry.lock` foi gerado com Poetry 2.4.1; `poetry check --lock` e os seis
testes automatizados passaram localmente com Python 3.14.
A sintaxe YAML do Compose foi validada, e o Uvicorn respondeu por HTTP real
nas rotas `/health` e `/pokemons/4`.

O fluxo completo em Docker foi aprovado em um servidor Linux do GitHub Actions:
build sem cache, instalação das dependências com Poetry, testes automatizados,
inicialização e verificação de saúde pelo Compose, consultas HTTP,
recarregamento do código pelo volume e encerramento dos containers.

[Execução aprovada da validação Docker](https://github.com/xMrTrendSetter/cursoebac6/actions/runs/47229679449).
Não foi necessário reiniciar o computador ou instalar Docker localmente para
realizar essa validação. Os comandos deste README permitem reproduzi-la.

O arquivo `pokedex.py` contém o exercício de terminal e é independente da API.
O catálogo HTTP fica em `catalogo.py`.

## Referências

- [FastAPI em containers](https://fastapi.tiangolo.com/deployment/docker/)
- [Instalação de dependências com Poetry](https://python-poetry.org/docs/cli/#install)
- [Ambientes virtuais do Poetry](https://python-poetry.org/docs/managing-environments/)
