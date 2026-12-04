import json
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
    # Open js file and remove necessary characters to enable conversion to json file
    # print(js_path,"\n")
    data = js_path.read_text(encoding="utf-8")
    # print(f"Final Character in {js_path} is : {data[-1]}\n")
    if data[-1] != "}":
        obj = data[data.find('{') : data.rfind('}')+1]
    else:
        obj = data[data.find('{') :]
    # Load as dictionary (rather than string) before saving as json
    try:
        jsonObj = json.loads(obj)
        Path(js_path.with_suffix(".json")).write_text(json.dumps(jsonObj, indent=2))
    except:
        print(f"Unable to load {js_path.name} using json module!\n")

"""
TODO: Look into why the code breaks when trying to convert Emerald.js to json. Look into demjson
"""

def main():
    
    """
    Iterate through subfolders in data/raw/trainer and save a separate json copy of every js file.
    """

    # map(convert_to_json, [f for f in Path(config.TRAINER_DIR).iterdir() if ((f.is_file()) and (f.suffix == ".js"))])

    for f in Path(config.TRAINER_DIR).rglob("*"):
        print(f)
        if (f.is_file()) and (f.suffix == ".js"):
            convert_to_json(f)


    # for f in Path(config.TRAINER_DIR).iterdir():

    #     print(f)
    #     if (f.is_file()) and (f.suffix == ".js"):
    #         convert_to_json(f)

    # gen_names = [gen.name for gen in config.TRAINER_JS_DIR.iterdir() if gen.is_dir()]

    # for name in gen_names:
    #     games = [g.name for g in Path(config.TRAINER_JS_DIR/name).iterdir() if ((g.is_file()) and (g.suffix == ".js"))]
    #     print(games)
    #     print("HI!")
    #     # convert_to_json(Path(config.TRAINER_JS_DIR / name))

if __name__ == "__main__":
    main()
