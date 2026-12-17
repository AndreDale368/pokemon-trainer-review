import demjson3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent)) # To enable import of config
import config

def convert_to_json(js_path):
    """
    Converts js file into a json file. The argument js file must contain a single js object only.

    ARGUMENTS: 
    - js_path: File path of the argument js file to be converted
    """

    print(f"Attempting to convert {js_path.name} to json...")
    # Open js file and remove necessary characters to enable conversion to json file
    data = js_path.read_text(encoding="utf-8")
    if data[-1] != "}":
        obj = data[data.find('{') : data.rfind('}')+1]
    else:
        obj = data[data.find('{') :]
    
    # Load as dictionary (rather than string) before saving as json
    try:
        jsonObj = demjson3.decode(obj, return_errors = True)
        Path(js_path.with_suffix(".json")).write_text(demjson3.encode(jsonObj[0], strict = False, compactly = False, indent_amount = 2))
        print(f"Successfully converted {js_path.name} to json!!\n")
    except:
        print(f"Unable to load {js_path.name} using demjson3!\n")


def main():
    """
    Iterate through subfolders in data/raw/trainer and save a separate json copy of every js file.
    """
    for f in Path(config.TRAINER_DIR).rglob("*"):
        if (f.is_file()) and (f.suffix == ".js"):
            # Skip conversion if json already exists and isn't empty
            if (Path(f.with_suffix(".json")).exists()) and (Path(f.with_suffix(".json"))):
                print(f"json file for {f.stem} already exists. Skipping {f.stem} conversion...\n")
            else:
                convert_to_json(f)

        # if (Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"]}_data.json").exists()) and (Path(f"{config.POKEAPI_DIR}/pokemon/{pokemon["name"]}_data.json")):
            # print(f"json file for {pokemon["name"]} already exists. Skipping {pokemon["name"]}...\n")

if __name__ == "__main__":
    main()
