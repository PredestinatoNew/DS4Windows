import os
import json

def main():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    json_path = os.path.join(root_dir, "DS4Windows", "Changelog.json")
    min_path = os.path.join(root_dir, "DS4Windows", "Changelog.min.json")

    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found.")
        return 1

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    with open(min_path, "w", encoding="utf-8") as f:
        json.dump(data, f, separators=(",", ":"), ensure_ascii=False)

    print(f"Successfully generated {min_path} from {json_path}")
    return 0

if __name__ == "__main__":
    main()
