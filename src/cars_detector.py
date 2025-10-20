from ultralytics import YOLO
import cv2
import numpy as np
from src.services.json_serv import load_parking_spots

class CarsDetector:
    def __init__(self, model_path="yolov8l.pt"):
       self.model = YOLO(model_path)

    def detect_cars(self, image_path, json_path = "data/parking_spots.json"):
        image = cv2.imread(image_path)
        if image is None:
            print(f"Ошибка: не удалось загрузить изображение по пути {image_path}")

        with open(json_path, "r") as f:
            parking_spots = load_parking_spots(json_path, [])

        results = self.model(image)
        cars = []

        for result in results:
            for box in result.boxes:
                if int(box.cls[0]) in [2, 5, 7] and float(box.conf[0]) > 0.3:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cars.append((x1, y1, x2, y2))

        result_image = image.copy()
        occupied_count = 0

        for i, spot in enumerate(parking_spots):
            spot_pts = np.array(spot, np.int32)
            spot_x1, spot_y1 = np.min(spot_pts, axis=0)
            spot_x2, spot_y2 = np.max(spot_pts, axis=0)

            occupied = False

            for car in cars:
                car_x1, car_y1, car_x2, car_y2 = car

                inter_x1 = max(spot_x1, car_x1)
                inter_y1 = max(spot_y1, car_y1)
                inter_x2 = min(spot_x2, car_x2)
                inter_y2 = min(spot_y2, car_y2)

                if inter_x1 < inter_x2 and inter_y1 < inter_y2:
                    inter_area = (inter_x2 - inter_x1) * (inter_y2 - inter_y1)
                    spot_area = (spot_x2 - spot_x1) * (spot_y2 - spot_y1)
                    
                    if inter_area / spot_area > 0.3:
                        occupied = True
                        break

            color = (0, 0, 255) if occupied else (0, 255, 0)
            cv2.polylines(result_image, [spot_pts], True, color, 2)

            if occupied:
                occupied_count += 1

            cv2.putText(result_image, f"Occupied: {occupied_count}/{len(parking_spots)}", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
            cv2.imshow("Parking", result_image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            
            print(f"Машин обнаружено: {occupied_count}/{len(parking_spots)}")
