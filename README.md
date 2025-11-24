
# a3s_to_json (WIP)
## Description
Converts [Arma3Sync](https://forums.bohemia.net/forums/topic/152942-arma3sync-launcher-and-addons-synchronization-software-for-arma-3/)'s binary file format (Java serialized objects) into a JSON representation.  
This fork operates entirely on local files: point it at an `.a3s` directory on disk and it will walk the binary metadata inside without touching the network.

## Requirements
 - Python (Tested with 3.7)
 - Java (Tested with 1.8.0_211)
 - All requirements listed in the [requirements.txt](https://github.com/Scarjit/a3s_to_json/blob/master/requirements.txt)

## Usage

 1. Install all requirements
 2. Clone the repository
 3. Ensure you have a local copy of the `.a3s` folder you want to inspect (for example `D:/mirror/.a3s`)
 4. Run:
```bash
python Parser.py <path_to_.a3s_dir> <output_json> [--scheme ftp]
```
5. Example:
```bash
python Parser.py D:/mirror/.a3s repo_dump.json
```

`--scheme` remains available for those rare cases where the autoconfig contains multiple URL configurations and you want to pick a specific one (defaults to `ftp`).

# Please note, that this project is WIP, the json output can change at any new commit !

## Licenses
a3s_to_json is developed under [Unlicense](https://github.com/arma3modorganizer/pyJParse/LICENSE).

## Credits

 - [Chris Frohoff for JDeserialize](https://github.com/frohoff/jdeserialize/tree/master/jdeserialize) [Public Domain]
 - [Jetbrains](https://www.jetbrains.com/) for PyCharm <3
