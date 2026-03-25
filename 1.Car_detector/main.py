from ultralytics import YOLO
import cv2

# 1. Modeli ýüklemek (Sizde bar bolan yolo8n.pt faýlynyň ýoly)
model = YOLO('C:/Users/PALWAN/Documents/Project/ALPR_project/model/yolov8n.pt')

# 2. Suratda obýektleri anyklamak (predict)
# 'source' ýerine öz suratyňyzyň adyny ýazyň
results = model.predict(source='C:/Users/PALWAN/Documents/Project/ALPR_project/input/image.jpg', conf=0.25)

# 3. Netijeleri ekranda görkezmek
for r in results:
    # Tapylan obýektleriň suraty (çyzgylary bilen)
    annotated_frame = r.plot()
    
    # Suraty penjirede açmak
    cv2.imshow("YOLOv8 Ulag Anyklamak", annotated_frame)

# Bir düwmä basylýança garaş we penjiräni ýap
cv2.waitKey(0)
cv2.destroyAllWindows()