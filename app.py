from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
import base64
from deepface import DeepFace
import logging

# Disable DeepFace's internal logging for a cleaner console
logging.getLogger("deepface").setLevel(logging.ERROR)

app = Flask(__name__)

# Pre-warm DeepFace to avoid lag on first request
def prewarm_models():
    print("--- [AI SYSTEM] INITIALIZING MODELS ---")
    try:
        # Create a dummy image (100x100 black square)
        dummy_img = np.zeros((100, 100, 3), dtype=np.uint8)
        # Run a minimal analysis to load weights
        DeepFace.analyze(dummy_img, actions=['emotion'], enforce_detection=False)
        print("--- [AI SYSTEM] CORE READY ---")
    except Exception as e:
        print(f"--- [AI SYSTEM] WARM-UP WARNING: {str(e)} ---")

prewarm_models()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json['image']
        encoded_data = data.split(',')[1]
        nparr = np.frombuffer(base64.b64decode(encoded_data), np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if img is None:
            return jsonify({'success': False, 'error': 'Failed to decode image'})

        # DeepFace analysis
        # actions=['emotion']: we only care about the mood
        # enforce_detection=False: don't crash if the face isn't perfect
        results = DeepFace.analyze(img, actions=['emotion'], enforce_detection=False)
        
        if len(results) > 0:
            # Extract the top emotion from the first detected face
            dominant_emotion = results[0]['dominant_emotion']
            print(f"--- AI ANALYSIS COMPLETE ---")
            print(f"Top Emotion: {dominant_emotion}")
            print(f"Full Results: {results[0]['emotion']}")
            
            return jsonify({
                'emotion': dominant_emotion, 
                'success': True
            })
        else:
            return jsonify({'success': False, 'error': 'No face detected in the frame'})

    except Exception as e:
        print(f"Analysis Error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    # Using threaded=False can sometimes help with TensorFlow memory issues in dev mode
    app.run(debug=True, port=5000)