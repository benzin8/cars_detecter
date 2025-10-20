import cv2
from src.services.json_serv import load_parking_spots, save_parking_spots
import numpy as np

class ParkingSpotsDetector:
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        self.parking_spots = []
        self.cars = 0
        self.json_path = "data/parking_spots.json"
        self.load_parking_spots = load_parking_spots
        self.save_parking_spots = save_parking_spots
        self.load_parking_spots(self.json_path, self.parking_spots)
        self.parking_spots = self.load_parking_spots(self.json_path, self.parking_spots) or []

    def select_parking_spots(self):
        points = []
        temp_image = self.image.copy()
        self.draw_existing_spots(temp_image)

        def mouse_callback(event, x, y, flags, param):
            if event == cv2.EVENT_LBUTTONDOWN:
                points.append((x,y))
                cv2.circle(temp_image, (x,y), 5, (0, 255, 90), -1)

                if len(points) % 4 == 0:
                    pts = np.array(points[-4:], np.int32)
                    cv2.polylines(temp_image, [pts], True, (0, 255, 90), 1)
                    cv2.putText(temp_image, f"Spot {len(points)//4}", (x, y-10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
                    
                cv2.imshow("Select Parking Spots", temp_image)

        cv2.imshow("Select Parking Spots", temp_image)
        cv2.setMouseCallback("Select Parking Spots", mouse_callback)

        while True:
            key = cv2.waitKey(1) & 0xFF

            if key == ord('c') and len(points) >= 4:
                if len(points) % 4 == 0:
                    for i in range(0, len(points), 4):
                        spot = points[i:i+4]
                        self.parking_spots.append(spot)

                    self.save_parking_spots(self.json_path, self.parking_spots)
                else:
                    print("Количество точек должно быть кратно 4 для определения парковочных мест.")
                break
            if key == ord('q'):
                break
        
        cv2.destroyAllWindows()

    def draw_existing_spots(self, image):
        for i, spot in enumerate(self.parking_spots):
            pts = np.array(spot, np.int32)
            cv2.polylines(image, [pts], True, (255, 0, 0), 1)  
            center = np.mean(pts, axis=0).astype(int)
            cv2.putText(image, f"Saved {i+1}", (center[0]-20, center[1]), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

    