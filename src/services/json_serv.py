import json

def load_parking_spots(json_path, parking_spots):
        try:
            with open(json_path, "r") as f:
                data = json.load(f)
                parking_spots = data.get("parking_spots", [])

                print(f"Загружено {len(parking_spots)} парковочных мест из {json_path}")
                return parking_spots

        except FileNotFoundError:
            print(f"Файл {json_path} не найден. Сначала выберите парковочные места.")
            return []

def save_parking_spots(json_path, parking_spots):
    data = {
        "parking_spots": parking_spots,
        "total_spots": len(parking_spots),
    }

    with open(json_path, "w") as f:
        json.dump(data, f, indent=4)
    print(f"💾 Сохранено {len(parking_spots)} парковочных мест в {json_path}")


def clear_json(json_path):
    data = {
        "parking_spots": [],
        "total_spots": 0,
    }

    with open(json_path, "w") as f:
        json.dump(data, f, indent=4)
    print(f"🗑️ Очищены парковочные места в {json_path}")

if __name__ == "__main__":
    clear_json("data/parking_spots.json")