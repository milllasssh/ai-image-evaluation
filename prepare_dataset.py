import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent

csv_path = root / "02_Dataset" / "image_metadata.csv"
json_path = root / "02_Dataset" / "tasks.json"

tasks = []
seen_ids = set()

with open(csv_path, encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row = {key: value.strip() for key, value in row.items()}

        image_id = row["image_id"]
        file_name = row["file_name"]

        if image_id in seen_ids:
            raise ValueError(f"Duplicate ID: {image_id}")

        seen_ids.add(image_id)

        image_path = root / "01_Source_Images" / file_name

        if not image_path.is_file():
            raise FileNotFoundError(image_path)

        task = {
            "data": {
                "image_id": image_id,
                "image": f"/data/local-files/?d=01_Source_Images/{file_name}",
                "prompt_id": row["prompt_id"],
                "prompt": row["prompt"],
                "category": row["category"]
            }
        }

        tasks.append(task)

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(tasks, file, indent=2, ensure_ascii=False)

print("Data validation: PASSED")
print(f"Total tasks created: {len(tasks)}")
print(f"JSON saved to: {json_path}")
