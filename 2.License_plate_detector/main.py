import os
os.environ['ULTRALYTICS_OFFLINE'] = 'True' 

from ultralytics import YOLO
import cv2
from ocr_engine import simwollary_oka 

# Modelleri ýükle
ulag_modeli = YOLO(r'C:/Users/PALWAN/Documents/Project/ALPR_project/model/yolov8n.pt')
nomer_modeli = YOLO(r'C:/Users/PALWAN/Documents/Project/ALPR_project/model/best.pt')

# Suraty oka
img = cv2.imread('C:/Users/PALWAN/Documents/Project/ALPR_project/input/image_1.jpg')

results_ulag = ulag_modeli.predict(img, classes=[2, 5, 7], conf=0.4)

for r in results_ulag:
    for box in r.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        ulag_crop = img[y1:y2, x1:x2] 
        
        # Nomeri gözle (iou goşuldy, bitewi tapmagy üçin)
        results_nomer = nomer_modeli.predict(ulag_crop, conf=0.3, iou=0.3)
        
        for rn in results_nomer:
            for n_box in rn.boxes:
                nx1, ny1, nx2, ny2 = map(int, n_box.xyxy[0])
                nomer_crop = ulag_crop[ny1:ny2, nx1:nx2] 
                
                # Teksti oka
                okalan_nomer = simwollary_oka(nomer_crop)
                print(f"Tapylan Ulag Belgisi: {okalan_nomer}")
                
                # --- WIZUAL ÜÝTGEŞMELER (Şertli görkezmek) ---
                
                # 1. HEMME ÝAGDAÝDA: Nomeriň töweregine çarçuwa çyzylýar
                cv2.rectangle(ulag_crop, (nx1, ny1), (nx2, ny2), (0, 255, 0), 3)
                
                # 2. DIŇE OKALSA: Tekst we fon goşulýar
                # .strip() boşluklary aýyrýar, eger tekst hakykatdan bar bolsa şerte girýär
                if okalan_nomer and len(okalan_nomer.strip()) > 0:
                    label = f"Nomer: {okalan_nomer}"
                    
                    # Dinamiki font ölçegi (surat kiçi bolsa sygmagy üçin)
                    h_c, w_c = ulag_crop.shape[:2]
                    f_scale = max(0.5, h_c / 500)
                    thick = max(1, int(h_c / 400))
                    
                    (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, f_scale, thick)
                    
                    # Ýazgy ýokarda sygmasa, aşakda görkez
                    t_y = ny1 - 10 if ny1 - h - 15 > 0 else ny2 + h + 15
                    
                    # Fon çyzmak
                    cv2.rectangle(ulag_crop, (nx1, t_y - h - 10), (nx1 + w, t_y + 5), (0, 255, 0), -1)
                    
                    # Tekst ýazmak
                    cv2.putText(ulag_crop, label, (nx1, t_y), 
                                cv2.FONT_HERSHEY_SIMPLEX, f_scale, (0, 0, 0), thick, cv2.LINE_AA)

# Netijäni görkez
cv2.imshow("ALPR Project - Final Display", img)
cv2.waitKey(0)
cv2.destroyAllWindows()