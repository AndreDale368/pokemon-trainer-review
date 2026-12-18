from pathlib import Path

POKEAPI_BASE_URL = "https://pokeapi.co/api/v2/"
POEKAPI_ENDPOINTS = ["pokemon", "move", "ability"]
# POKEMON_NAME = "aegislash-blade"
POKEMON_NAME = "bulbasaur"

# POKEMON_NAME = ""


REPO_ROOT = Path(__file__).resolve().parent
RAW_DATA_DIR = REPO_ROOT / "data" / "raw"
TRAINER_DIR = RAW_DATA_DIR / "trainer"
POKEAPI_DIR = RAW_DATA_DIR / "pokeapi"
