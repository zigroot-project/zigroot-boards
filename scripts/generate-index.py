#!/usr/bin/env python3
"""Generate index.json from */board.toml"""

import json
import tomllib
from datetime import datetime, timezone
from pathlib import Path

def main():
    boards = []
    for board_path in sorted(Path(".").glob("*/board.toml")):
        board_dir = board_path.parent
        with open(board_path, "rb") as f:
            data = tomllib.load(f)

        board = data.get("board", {})
        boards.append({
            "name": board.get("name", board_dir.name),
            "description": board.get("description", ""),
            "arch": board.get("cpu", "").split("_")[0] if board.get("cpu") else "",
            "target": board.get("target", "")
        })

    index = {
        "version": 1,
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "boards": boards
    }

    with open("index.json", "w") as f:
        json.dump(index, f, indent=2)

    print(f"Generated index.json with {len(boards)} boards")

if __name__ == "__main__":
    main()
