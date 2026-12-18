import demjson3
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import config


def call_endpoint(url):
    """
    Fetches the data from a particular url
    """
    response = requests.get(url) 

    if response.status_code == 200:
        # print("Data retrieved!")
        data = response.json()
        return data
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


def fetch_data(pokeapi_endpoints = ["pokemon", "move", "ability"]):
    """
    Fetches game data from pokeapi for the argument endpoints
    By default, fetches the page for each Pokémon/move/ability and save the raw responses. 
    The data for each Pokémon/move/ability is saved to an individual json file
    """

    for endpoint in pokeapi_endpoints: 

        print("-------------------------")
        print(f"EXTRACTING {endpoint} DATA...")
        print("-------------------------\n")
        
        url = f"{config.POKEAPI_BASE_URL}/{endpoint}"

        # Fetch name and url for every page in current endpoint
        response = requests.get(url, params={"limit" : 10000}) 

        if response.status_code == 200:
            # print("Data retrieved!")
            page_names = response.json()
            
            # Track data fetching progress
            page_count = 0 
            max_count = page_names["count"]

        else:
            print(f"Failed to retrieve data {response.status_code}")

        # Store raw pagelist from pokeapi
        Path.mkdir(Path(f"{config.POKEAPI_DIR}/{endpoint}"), parents=True, exist_ok=True)
        Path(f"{config.POKEAPI_DIR}/{endpoint}/{endpoint}_list_raw.json").write_text(demjson3.encode(page_names, strict = False, compactly = False, indent_amount = 2))

        # Create subdirectories to store page data. 
        # Each subdirectory contains data for all pokemon/moves/abilities that start with the given letter
        create_alphabet_subdirectories(f"{config.POKEAPI_DIR}/{endpoint}")

        # Fetch the game data from each page
        for page in page_names["results"]:
            page_count += 1
            # If file already exists and is not empty, skip creating file
            if (Path(f"{config.POKEAPI_DIR}/{endpoint}/{page["name"][0].lower()}/{page["name"]}_data.json").exists()) and (Path(f"{config.POKEAPI_DIR}/{endpoint}/{page["name"][0].lower()}/{page["name"]}_data.json")):
                print(f"json file for {page["name"].upper()} already exists. Skipping {page["name"].upper()}... ({page_count}/{max_count})\n")
            else:
                print(f"Fetching game data on {page["name"].upper()}... ({page_count + 1}/{max_count})")

                try:
                    page_data = call_endpoint(page["url"])
                    Path(f"{config.POKEAPI_DIR}/{endpoint}/{page["name"][0].lower()}/{page["name"]}_data.json").write_text(demjson3.encode(page_data, strict = False, compactly = False, indent_amount = 2))
                    print(f"{page["name"].upper()} data fetched!!\n")
                except:
                    print(f"Unable to fetch data on {page["name"].upper()}!\n")

        print("-------------------------")
        print(f"FINISHED EXTRACTING {endpoint} DATA!!")
        print("-------------------------\n\n")

def main():
    fetch_data(config.POEKAPI_ENDPOINTS)  
    # fetch_data(["move"])

if __name__ == "__main__":
    main()