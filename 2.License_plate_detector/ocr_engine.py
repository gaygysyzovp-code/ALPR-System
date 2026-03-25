import easyocr

# Reader-y bir gezek global derejede ýükleýäris (tizligi artdyrmak üçin)
reader = easyocr.Reader(['en'], gpu=False)

def simwollary_oka(cropped_img):
    """
    Bu funksiýa kesilen nomer suratyny alýar 
    we tekst görnüşinde yzyna berýär.
    """
    if cropped_img is None:
        return ""

    # OCR arkaly oka
    results = reader.readtext(cropped_img)
    
    nomer_tekst = ""
    for (bbox, text, prob) in results:
        # Harplary arassala we uly harp et
        res = "".join(text.split()).upper()
        nomer_tekst += res

    return nomer_tekst