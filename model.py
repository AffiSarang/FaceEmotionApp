import cv2
from deepface import DeepFace

def detect_emotion(image_path):
    try:
        result = DeepFace.analyze(
            img_path=image_path,
            actions=['emotion'],
            detector_backend='opencv',
            enforce_detection=False     # <-- THIS FIXES THE ERROR
        )
        return result[0]['dominant_emotion']
    except Exception as e:
        return f"Error: {str(e)}"
