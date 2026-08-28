# Emo-Tune Pro 🎵🤖

![Emo-Tune Pro Banner](static/emotune_banner.png)

Emo-Tune Pro is an immersive, real-time AI-powered web application that listens to your emotions and aligns your music to match your vibe. By leveraging computer vision and deep learning, Emo-Tune scans your facial expressions via your webcam, determines your dominant mood, dynamically transforms the UI styling to match your emotional state, and loads curated Spotify playlists instantly.

Whether you're feeling energetic and happy, focused and neutral, or looking for comforting melodies to soothe a sad mood, Emo-Tune serves as your personal acoustic mirror.

---

## ✨ Features

- 🤖 **AI-Driven Emotion Classification**  
  Powered by `DeepFace`, the application processes facial expressions to identify 7 distinct moods: **Happy, Sad, Angry, Fear, Surprise, Neutral, and Disgust**.
  
- 🎨 **Dynamic Glassmorphism UI**  
  An ultra-premium, dark-mode dashboard styled with futuristic neon overlays, biometrics scanner HUD corners, glowing radar pulses, and rotating mesh orbs that dynamically shift speed, scale, and colors (e.g., golden yellow for happy, soft blue for sad, fiery red for angry) based on your emotion.
  
- ⚡ **Zero-Lag Startup Pre-warming**  
  Pre-warms the DeepFace neural models on backend initialization using dummy data, ensuring instant results from your very first scan without execution lag.

- 🎵 **Embedded Spotify Integration**  
  Instantly embeds a curated Spotify playlist aligned to your vibe. You can play, pause, and preview tracks directly within the app interface.
  
- 🎥 **Dual-Mode Scan Engine**  
  - **Manual Scan**: Trigger instant checks at the click of a button.
  - **Live Scan**: Toggle hands-free, automated monitoring that samples your mood every 5 seconds, updating your tracks and themes seamlessly as your expressions shift.

- 🕒 **Vibe History Log**  
  Keep track of your shifting emotional states over time with a running history log showing your last 4 detected vibes along with precise timestamps.

---

## 🛠️ Tech Stack

### Frontend
* **Structure & UI**: HTML5 with semantic markups
* **Styling**: Vanilla CSS3 featuring custom properties, modern fluid grid layouts, premium keyframe animations, and a responsive glassmorphic backdrop-filter
* **Fonts**: `Outfit` and `Space Grotesk` served dynamically via Google Fonts
* **Logic**: Vanilla ES6 JavaScript utilizing the Web Media Devices API for secure camera streaming

### Backend
* **Server Framework**: Python 3 with Flask
* **Computer Vision**: OpenCV (`cv2`) for frame decoding, NumPy for array manipulations
* **Deep Learning Engine**: `DeepFace` (TensorFlow/Keras backend) for high-accuracy emotion recognition

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.8 or higher installed on your machine
- A built-in or external USB webcam

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/MoodMusic.git
cd MoodMusic
```

### 2. Set Up a Virtual Environment (Recommended)
**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```
**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
> **Note:** The first time you install and run the application, `DeepFace` will automatically download the pre-trained weights for the emotion detection model. This is done once and cached locally.

---

## 🎮 How to Run

1. Run the Flask server:
   ```bash
   python app.py
   ```
2. Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```
3. Allow camera permissions when prompted.
4. Click **Analyze Mood** to manually capture your current vibe, or toggle the **LIVE SCAN** switch in the top-right corner to allow the AI to dynamically adapt your music as your expressions change.

---

## 🔍 How it Works

```
[Webcam Stream] ──(JS Capture)──> [Canvas (480x360)] ──(Base64 Encoding)──┐
                                                                          │ (POST /predict)
[Spotify Embed] <──(UI Shift)─── [Flask Backend] <──(DeepFace Predict)────┘
```

1. **Capture**: The browser streams your webcam using the MediaDevices API. When a scan is initiated, a frame is captured and drawn onto an invisible HTML5 canvas at a compressed resolution ($480 \times 360$ px) to optimize transmission speed.
2. **Transmission**: The frame is serialized into a Base64-encoded JPEG string and POSTed to `/predict` as a JSON payload.
3. **Inference**: The Flask server decodes the Base64 stream into a NumPy array and passes it to the `DeepFace.analyze` pipeline with `enforce_detection=False` to ensure stability even in low-light conditions.
4. **Feedback**: The dominant emotion is returned to the frontend. The JS interface updates the document style variables, shifts background animations, loads the corresponding Spotify iframe playlist, and appends a record to the Vibe History list.

---

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).
