from pathlib import Path
import json

PRESETS_PATH = Path.cwd() / "presets.json"

def get_preset(num: int) -> list:
    positions = []
    with open(PRESETS_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)
        for pos in data["presets"][str(num)]:
            positions.append((pos["x"], pos["y"]))

    return positions

def save_preset(positions: set) -> None:
    if len(positions) < 1: 
        print("Nothing to save")
        return

    with open(PRESETS_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)
        entry_count = len(data["presets"])

    out = []
    for pos in positions:
        x, y = pos
        out.append({"x": x, "y": y})
    data["presets"][str(entry_count + 1)] = out

    with open(PRESETS_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"Saved to Preset {entry_count+1}")
if __name__ == "__main__":
    print(get_preset(1))