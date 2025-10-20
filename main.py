from src import ParkingSpotsDetector, CarsDetector

image_path = "images/parking.jpg"

def main():
    print("🚗 Система детекции парковочных мест")
    print("1. Разметить парковочные места")
    print("2. Детектировать машины")
    print("3. Очистить файл с парковочными местами")
    
    choice = input("Выберите действие (1 или 2 или 3): ")
    
    if choice == "1":
        # Режим разметки парковочных мест
        detector = ParkingSpotsDetector(image_path=image_path)
        detector.select_parking_spots()
    
    elif choice == "2":
        # Режим детекции машин
        detector = CarsDetector()
        detector.detect_cars(image_path)

    elif choice == "3":
        from src.services.json_serv import clear_json
        clear_json("data/parking_spots.json")
        print("🗑️ Файл с парковочными местами очищен.")
    
    else:
        print("❌ Неверный выбор")

if __name__ == "__main__":
    while True:
        main()
        if input("Нажмите 'q' для выхода или любую другую клавишу для продолжения: ").lower() == 'q':
            break
        print("==============================")