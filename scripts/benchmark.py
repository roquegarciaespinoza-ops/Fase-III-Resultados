import json,time,statistics
from scripts.evaluar_ocr_sintetico import imagen
from app.main import reconocer_texto,normalizar
from PIL import ImageOps
import pytesseract
def run():
    rows=[]
    for label in ("1234ABC","5678DEF","9999ZZZ","4321XYZ"):
        im=imagen(label,"limpia")
        for mode in ("baseline","single_pass"):
            t=time.perf_counter()
            if mode=="baseline":
                pred,_=reconocer_texto(im)
            else:
                pred=normalizar(pytesseract.image_to_string(ImageOps.autocontrast(ImageOps.grayscale(im)),config="--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"))
            rows.append(dict(label=label,mode=mode,correct=pred==label,ms=round((time.perf_counter()-t)*1000,2)))
    summary={m:dict(accuracy=sum(x["correct"] for x in rows if x["mode"]==m)/4,median_ms=statistics.median(x["ms"] for x in rows if x["mode"]==m)) for m in ("baseline","single_pass")}
    print(json.dumps(dict(scope="synthetic clean plates only; exploratory",rows=rows,summary=summary),indent=2))
if __name__=="__main__":run()
