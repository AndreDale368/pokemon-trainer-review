import demjson3
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import config


"""TODO: Look into creating subdirectories for each pokemon game generation to store the [pokemon name]_data.json files"""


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


def create_alphabet_subdirectories(root_path):
    """
    Creates a subdirectory in root path for each letter of the alphabet
    """

    alphabet = "abcdefghijklmnopqrstuvwxyz"

    for letter in alphabet:
        letter_path = Path(f"{root_path}/{letter}")
        Path.mkdir(letter_path, parents=True, exist_ok=True)


def fetch_all_pokemon_data():
    """
    Fetch the page for each Pokémon and save the raw responses. The data for each Pokémon is saved to an individual json file
    """
    # Fetch name and url for every pokemon

    url = f"{config.POKEAPI_BASE_URL}/pokemon"
    # "count" = 1351, used limit of 10000 to handle future Pokémon additions
    response = requests.get(url, params={"limit" : 10000}) 

    if response.status_code == 200:
        # print("Data retrieved!")
        pokemon_names = response.json()
    else:
        print(f"Failed to retrieve data {response.status_code}")

    # Store raw pokemon data from pokeapi
    Path.mkdir(Path(f"{config.POKEAPI_DIR}/pokemon"), parents=True, exist_ok=True)
    Path(f"{config.POKEAPI_DIR}/pokemon/pokemon_data_raw.json").write_text(demjson3.encode(pokemon_names, strict = False, compactly = False, indent_amount = 2))

    # Create subdirectories to store pokemon data. 
    # Each subdirectory contains data for all pokemon that start with the given letter
    create_alphabet_subdirectories(f"{config.POKEAPI_DIR}/pokemon")


    # Fetch the game data for each Pokémon
    for pokemon in pokemon_names["results"]:

        # If file already exists and is not empty, skip creating file
        if (Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"][0].lower()}/{pokemon["name"]}_data.json").exists()) and (Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"][0].lower()}/{pokemon["name"]}_data.json")):
            print(f"json file for {pokemon["name"]} already exists. Skipping {pokemon["name"]}...\n")
        else:
            print(f"Fetching game data on {pokemon["name"]}...")

        # # If file already exists and is not empty, skip creating file
        # if (Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"]}_data.json").exists()) and (Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"]}_data.json")):
        #     print(f"json file for {pokemon["name"]} already exists. Skipping {pokemon["name"]}...\n")
        # else:
        #     print(f"Fetching game data on {pokemon["name"]}...")

            try:
                pokemon_data = call_pokemon_endpoint(pokemon["url"])
                Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"][0].lower()}/{pokemon["name"]}_data.json").write_text(demjson3.encode(pokemon_data, strict = False, compactly = False, indent_amount = 2))
                print(f"{pokemon["name"]} data fetched!!\n")
            except:
                print(f"Unable to fetch data on {pokemon["name"]}!\n")



def main():
  
    fetch_all_pokemon_data()

if __name__ == "__main__":
    main()