# 🚗 Smart ALPR (Automatic License Plate Recognition)

Bu proýekt awtoulaglary we olaryň döwlet belgilerini anyklamak üçin niýetlenen iki basgançakly AI ulgamydyr.

## 📂 Proýekt Bölümleri

### 1. 🏎️ Car Detector
Ulaglary (awtoulag, awtobus, ýük ulagy) umumy kadrda anyklaýan we olary kesip alýan (Crop) modul.
* **Tehnologiýa:** YOLOv8n

### 2. 🆔 License Plate Detector
Kesilen ulag suratynyň içinden döwlet belgisini tapýan we okaýan modul.
* **OCR:** EasyOCR (simwollary tekst görnüşine geçirýär).
* **Akylly Wizualizasiýa:** Eger nomer dury bolsa ekranda tekst ýazylýar, anyk däl bolsa diňe ýaşyl çarçuwa çyzylýar.

## 🛠️ Nädip ulanmaly?

1.  Kitaphanalary gurna:
    pip install ultralytics opencv-python easyocr torch

2.  Modelleri goý:
     `models/` papkasyna `yolov8n.pt` we `best.pt` faýllaryny ýükläň.
3.  Programmany işlet:
    python 2.License_plate_detector/main.py

## ✨ Aýratynlyklary
 4GB RAM üçin optimizirlenen.
 Dinamiki font sazlamalary (Surat kiçi bolsa-da tekst sygýar).
 Selective Display (Diňe okalýan nomerleri görkezmek).