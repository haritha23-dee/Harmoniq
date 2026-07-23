import cv2
import time
import os
from dotenv import load_dotenv

# Load environment variables FIRST
load_dotenv()

if not os.getenv("SPOTIFY_CLIENT_ID") or not os.getenv("SPOTIFY_CLIENT_SECRET"):
    print("FATAL ERROR: SPOTIFY_CLIENT_ID or SPOTIFY_CLIENT_SECRET missing in .env file.")
    exit(1)

from app.ml.emotion_detection import EmotionDetector
from app.ml.recommendation_engine import MusicRecommender

def run_test():
    print("\n--- Starting Harmoniq ML Core Test ---")
    
    # We removed the try/except so Python tells us exactly where it breaks if it fails!
    detector = EmotionDetector()
    recommender = MusicRecommender()
    
    # 2. Open local laptop webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("\n Webcam opened! Look at the camera.")
    print(" Scanning every 10 seconds to prevent Spotify API rate-limiting.")
    print(" Press 'q' inside the video window to quit.\n")

    last_scan_time = time.time()
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        cv2.imshow("Harmoniq AI - Local Test (Press Q to quit)", frame)
        current_time = time.time()
        
        if current_time - last_scan_time >= 10.0:
            print("\nCapturing frame... Analyzing emotion...")
            
            emotion, confidence = detector.predict_frame(frame)
            print(f"Detected Emotion: {emotion} (Confidence: {confidence}%)")
            
            test_languages = ["Tamil", "English"]
            test_artists = ["Anirudh Ravichander", "The Weeknd"]
            
            print(f"Fetching Spotify tracks for {emotion} vibe...")
            
            try:
                playlist = recommender.generate_playlist(
                    emotion=emotion, 
                    languages=test_languages, 
                    artists=test_artists, 
                    limit=4
                )
                
                print(f"Success! Found {len(playlist)} tracks:")
                for i, song in enumerate(playlist, 1):
                    print(f"   {i}. {song['name']} by {song['artist']} (Lang: {song['source_language']})")
                    
            except Exception as e:
                print(f"Spotify API Fetch Failed: {e}")
                
            last_scan_time = current_time

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\nShutting down...")
            break

    cap.release()
    cv2.destroyAllWindows()
    print("--- Test Finished Cleanly ---")

if __name__ == "__main__":
    run_test()