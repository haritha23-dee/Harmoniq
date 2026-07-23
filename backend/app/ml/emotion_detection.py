import cv2
import numpy as np
from deepface import DeepFace

class EmotionDetector:
    def __init__(self):
        print("Loading DeepFace Model... (This takes a few seconds)")
        try:
            # Warm-up the model with a blank image so the first real scan is fast
            blank_image = np.zeros((224, 224, 3), dtype=np.uint8)
            DeepFace.analyze(blank_image, actions=['emotion'], enforce_detection=False, detector_backend='retinaface')
            print("DeepFace Emotion Model is Loaded and Ready!")
        except Exception as e:
            print(f"Warning during warmup: {e}")

    def predict_frame(self, frame: np.ndarray) -> tuple[str, float]:
        """Processes a direct OpenCV frame (used for our local testing)"""
        try:
            results = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False, detector_backend='retinaface')
            first_face = results[0]
            dominant_emotion = first_face['dominant_emotion'].capitalize()
            confidence = float(first_face['emotion'][dominant_emotion.lower()])
            return dominant_emotion, round(confidence, 2)
        except ValueError:
            # If no face is found at all
            return "Neutral", 0.0

    def predict_from_bytes(self, image_bytes: bytes) -> tuple[str, float]:
        """Processes bytes sent from the Frontend via API"""
        nparr = np.frombuffer(image_bytes, np.uint8)
        
        #changed cv2.imdecode_color to cv2.IMREAD_COLOR
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if frame is None:
            raise ValueError("Could not decode image bytes.")
        return self.predict_frame(frame)