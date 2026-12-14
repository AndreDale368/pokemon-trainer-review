import demjson3
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import config

def call_pokemon_endpoint(name = ""):
    """
    If a Pokémon name is used as an argument, the function returns all the data for that Pokémon
    If a Pokémon is not specified, the function returns the names and urls containing data for every Pokémon
    """
    url = f"{config.POKEAPI_BASE_URL}/pokemon/{name}"
    # "count" = 1351, use limit of 10000 to future Pokémon additions
    response = requests.get(url, params={"limit" : 10000}) 

    if response.status_code == 200:
        # print("Data retrieved!")
        pokemon_data = response.json()
        return pokemon_data
    else:
        print(f"Failed to retrieve data {response.status_code}")


def list_pokemon_names(pokemon_data):
    # Print Pokémon names obtained from pokeapi call
    for pokemon in pokemon_data["results"]:
        print(pokemon["name"])
    pass


def call_pokemon_endpoint(url):
    """
    Fetches the data for a particular Pokémon
    """
    response = requests.get(url) 

    if response.status_code == 200:
        # print("Data retrieved!")
        pokemon_data = response.json()
        return pokemon_data
    else:
        print(f"Failed to retrieve data {response.status_code}")


def fetch_all_pokemon_data():
    """
    Fetch the page for each Pokémon and save the raw responses. The data for each Pokémon is saved to an individual json file
    """
    # Fetch name and url for every pokemon
    # pokemon_info = call_pokemon_endpoint

    url = f"{config.POKEAPI_BASE_URL}/pokemon"
    # "count" = 1351, used limit of 10000 to handle future Pokémon additions
    response = requests.get(url, params={"limit" : 10000}) 

    if response.status_code == 200:
        # print("Data retrieved!")
        pokemon_names = response.json()
    else:
        print(f"Failed to retrieve data {response.status_code}")

    # Store raw pokemon data from pokeapi
    Path.mkdir(Path(f"{config.POKEAPI_DIR}/pokemon/all"), parents=True, exist_ok=True)
    Path(f"{config.POKEAPI_DIR}/pokemon/all/pokemon_data_raw.json").write_text(demjson3.encode(pokemon_names, strict = False, compactly = False, indent_amount = 2))

    # Fetch the game data for each Pokémon
    for pokemon in pokemon_names["results"]:

        # If file already exists and is not empty, skip creating file
        if (Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"]}_data.json").exists()) and (Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"]}_data.json")):
            print(f"json file for {pokemon["name"]} already exists. Skipping {pokemon["name"]}...\n")
        else:
            print(f"Fetching game data on {pokemon["name"]}...")

            try:
                pokemon_data = call_pokemon_endpoint(pokemon["url"])
                Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"]}_data.json").write_text(demjson3.encode(pokemon_data, strict = False, compactly = False, indent_amount = 2))
                print(f"{pokemon["name"]} data fetched!!\n")
            except:
                print(f"Unable to fetch data on {pokemon["name"]}!\n")






def main():
    # pokemon_info = call_pokemon_endpoint(config.POKEMON_NAME)
    # if pokemon_info:
    #     # Only print Pokémon data if an individual Pokémon is specified in config.py 
    #     if config.POKEMON_NAME == "":
    #         Path(f"{config.POKEAPI_DIR}/pokemon_data_raw.json").write_text(demjson3.encode(pokemon_info, strict = False, compactly = False, indent_amount = 2))
    #         # list_pokemon_names(pokemon_info)
            
    #     else: 
    #         print(f"Name: {pokemon_info["name"].capitalize()}")
    #         print(f"ID: {pokemon_info["id"]}")
    #         print(f"Height: {pokemon_info["height"]}")
    #         print(f"Weight: {pokemon_info["weight"]}")
    #         print(f"Forms: {pokemon_info["forms"]}")
    #         print(f"Base Stats: {pokemon_info["stats"]}")
    #         print(f"Past Base Stats: {pokemon_info["past_stats"]}")
    #         Path(f"{config.POKEAPI_DIR}/{config.POKEMON_NAME}.json").write_text(demjson3.encode(pokemon_info, strict = False, compactly = False, indent_amount = 2))


    fetch_all_pokemon_data()

if __name__ == "__main__":
    main()