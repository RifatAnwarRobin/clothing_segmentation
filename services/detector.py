from io import BytesIO
import streamlit as st
import numpy as np
from PIL import Image
from ultralytics import YOLO

@st.cache_resource
def load_detector(weights: str = "yolo26n.pt") -> YOLO:
    return YOLO(weights)

def detect_objects(raw_bytes: bytes, conf: float = 0.25) -> tuple[np.ndarray, list[dict]]:
    # image = Image.open(BytesIO(raw_bytes)).convert("RGB")
    image = Image.open(BytesIO(raw_bytes))
    model = load_detector()

    results = model.predict(image, conf=conf, verbose=False)
    print(f"\n..................\nDetected: {len(results[0].boxes)} objects.\nResults: {type(results)}\n {results}")
    res = results[0]

    # Ultralytics plot() returns a NumPy array ready for st.image
    annotated = res.plot()

    rows: list[dict] = []
    if res.boxes is not None:
        for cls_id, score in zip(res.boxes.cls, res.boxes.conf):
            rows.append({
                "label": model.names[int(cls_id)],
                "confidence": round(float(score), 2),
            })

    return annotated, rows