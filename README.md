# Air Drawing Using Hand Gesture Recognition

## Project Description

**Air Drawing Using Hand Gesture Recognition** is a real-time computer vision application that allows users to draw on a virtual canvas using hand gestures and finger positions detected through a webcam. The application uses **MediaPipe's Hand Landmarker** to track hand landmarks and enables drawing by detecting a pinch gesture between the index finger and thumb.

This project demonstrates advanced computer vision techniques including hand detection, landmark tracking, gesture recognition, and smooth drawing mechanics.

---

## Features

- ✋ **Real-time Hand Detection**: Detects and tracks up to 2 hands simultaneously
- 🎨 **Gesture-based Drawing**: Draw by bringing the index finger and thumb together (pinch gesture)
- 🌈 **Multiple Colors**: Switch between Red, Green, Blue, and Yellow colors
- 📏 **Adjustable Brush Size**: Increase or decrease brush thickness dynamically
- ✨ **Smooth Drawing**: Exponential moving average smoothing for smooth curved lines
- 🔄 **Clear Canvas**: One-click button to clear the entire drawing
- 💾 **Save Drawings**: Save your artwork as PNG images
- 📊 **Visual Feedback**: See cursor color change (Green = Drawing, Red = Hovering)
- 🖥️ **High Resolution**: Supports up to 1280x720 resolution for better clarity

---

## How It Works

### Hand Detection and Tracking
1. **MediaPipe Hand Landmarker**: The application uses MediaPipe's pre-trained hand landmarker model to detect hand landmarks in the video feed
2. **Landmark Points**: 21 key points are detected for each hand, including:
   - Index Finger Tip (Landmark 8)
   - Thumb Tip (Landmark 4)
   - Other finger and hand joint positions

### Drawing Mechanism
1. **Pinch Detection**: The distance between the index finger tip and thumb tip is constantly calculated
2. **Hysteresis Logic**: 
   - Drawing starts when pinch distance < 30 pixels (tight pinch)
   - Drawing stops when pinch distance > 50 pixels (open hand)
   - This prevents accidental drawing due to small hand movements

### Smoothing Algorithm
- Uses **Exponential Moving Average (EMA)** to smooth brush strokes
- Formula: `smoothed_point = previous_point + (current_point - previous_point) × smooth_factor`
- Reduces jitter and creates natural-looking curved lines

### Canvas Merging
- Drawing happens on a separate canvas layer
- The live video feed is merged with the drawing canvas using bitwise operations
- This creates a transparent drawing effect over the video

---

## Folder Structure

```
Air Drawing Using Hand Gesture Recognition/
│
├── main.py                          # Main application file
├── diagnose_mp.py                   # MediaPipe diagnostic script
├── hand_landmarker.task             # Pre-trained hand detection model
├── requirements.txt                 # Python dependencies
├── run_app.bat                      # Batch script to run the application
├── README.md                        # This documentation file
├── __pycache__/                     # Python cache directory (auto-generated)
└── air_drawing.png                  # Output file (generated when saving)
```

### File Descriptions

| File | Purpose |
|------|---------|
| `main.py` | Core application containing hand detection, drawing logic, and UI |
| `diagnose_mp.py` | Diagnostic tool to check MediaPipe installation and version |
| `hand_landmarker.task` | Pre-trained machine learning model for hand landmark detection |
| `requirements.txt` | List of Python packages required for the project |
| `run_app.bat` | Windows batch script to easily launch the application |
| `__pycache__/` | Auto-generated Python bytecode cache (can be deleted) |

---

## Requirements

### System Requirements
- **OS**: Windows 10/11 (or Linux/macOS with Python installed)
- **Webcam**: Working webcam/camera
- **RAM**: 4GB minimum
- **Python**: Python 3.7 or higher

### Python Dependencies
```
opencv-python      # Computer vision library for image processing
mediapipe          # Google's MediaPipe framework for hand detection
numpy              # Numerical computing library
```

---

## Installation

### Step 1: Install Python
Download and install Python 3.8+ from [python.org](https://www.python.org/)
- Make sure to check "Add Python to PATH" during installation

### Step 2: Install Dependencies

**Option A - Using the batch file (Windows)**
```bash
run_app.bat
```
This will automatically install requirements and run the application.

**Option B - Manual installation**
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install opencv-python mediapipe numpy
```

### Step 3: Verify Installation (Optional)
Run the diagnostic script to check MediaPipe setup:
```bash
python diagnose_mp.py
```

### Step 4: Run the Application
```bash
python main.py
```

Or double-click `run_app.bat`

---

## Usage Guide

### Starting the Application
1. Open command prompt in the project folder
2. Run: `python main.py`
3. Allow camera access when prompted
4. A window titled "Air Drawing" will appear with your webcam feed

### Drawing
1. **Pinch Your Fingers**: Bring your index finger and thumb close together to start drawing
2. **Move Your Hand**: Move your index finger across the screen to draw
3. **Release Pinch**: Move your index finger and thumb apart to stop drawing

### Visual Feedback
- **Green Circle**: Indicates drawing mode is active (fingers are pinched)
- **Red Circle**: Indicates hovering mode (fingers are separated)
- **Clear Button**: Red button in the top-right corner - point your index finger at it to clear

### Keyboard Controls

| Key | Function |
|-----|----------|
| `R` | Change color to Red |
| `G` | Change color to Green |
| `B` | Change color to Blue |
| `Y` | Change color to Yellow |
| `+` or `=` | Increase brush thickness |
| `-` | Decrease brush thickness |
| `S` | Save current drawing as `air_drawing.png` |
| `Q` | Quit the application |

### Example Workflow
1. Start the application
2. Make a pinch gesture to start drawing
3. Draw a shape by moving your hand
4. Press 'R' to change the color to red
5. Continue drawing with the new color
6. Press '+' to increase brush size
7. Press 'S' to save your artwork
8. Press 'Q' to exit

---

## Configuration

### Adjustable Parameters (in main.py)

```python
# Webcam Resolution
cap.set(3, 1280)  # Width
cap.set(4, 720)   # Height

# Drawing Configuration
draw_color = (255, 0, 0)           # Initial color (BGR format)
brush_thickness = 5                # Initial brush size in pixels
smooth_factor = 0.5                # Smoothing strength (0.0-1.0)
                                   # Lower = smoother but more lag
                                   # Higher = more responsive but jittery

# Hand Detection Confidence
min_hand_detection_confidence=0.8   # Detection confidence threshold
min_hand_presence_confidence=0.8    # Presence confidence threshold
min_tracking_confidence=0.8         # Tracking confidence threshold

# Pinch Detection Thresholds
# Drawing starts when < 30
# Drawing stops when > 50
```

#### Fine-tuning Tips
- **More Smooth Strokes**: Decrease `smooth_factor` (e.g., 0.3)
- **More Responsive**: Increase `smooth_factor` (e.g., 0.7)
- **Better Hand Detection**: Lower confidence thresholds slightly
- **Lenient Pinch**: Increase distance thresholds (30 and 50)

---

## Technical Details

### Color Format (BGR)
The application uses OpenCV's BGR (Blue-Green-Red) color format instead of standard RGB:
- Red: `(0, 0, 255)`
- Green: `(0, 255, 0)`
- Blue: `(255, 0, 0)`
- Yellow: `(0, 255, 255)`

### Hand Landmarks (21 points)
MediaPipe detects 21 key landmarks per hand:
- **8**: Index Finger Tip (used for drawing)
- **4**: Thumb Tip (used for pinch detection)
- **0-3**: Thumb joints
- **5-8**: Index finger joints
- **9-12**: Middle finger joints
- **13-16**: Ring finger joints
- **17-20**: Pinky finger joints

### Image Processing
- **Flip**: Image is flipped horizontally for natural mirror-like interaction
- **Color Conversion**: RGB conversion is done for MediaPipe compatibility
- **Canvas Merging**: Bitwise AND/OR operations blend the drawing with the video feed

---

## Troubleshooting

### Problem: Application won't start

**Solution**:
1. Verify Python is installed: `python --version`
2. Install requirements: `pip install -r requirements.txt`
3. Check if mediapipe is installed: `python diagnose_mp.py`

### Problem: Hand detection not working

**Solution**:
1. Ensure webcam is connected and working
2. Check lighting conditions (ensure adequate light)
3. Try lowering confidence thresholds in `main.py`
4. Make sure at least one full hand is visible to the camera

### Problem: Drawing is too jittery

**Solution**:
1. Increase `smooth_factor` in `main.py` (try 0.6 or 0.7)
2. Improve lighting conditions
3. Keep hand closer to camera
4. Increase `min_hand_presence_confidence` slightly

### Problem: Drawing is too laggy

**Solution**:
1. Decrease `smooth_factor` in `main.py` (try 0.3 or 0.4)
2. Lower webcam resolution in `main.py`
3. Close other applications using the camera

### Problem: Pinch detection too sensitive

**Solution**:
1. Increase the distance thresholds in the code:
   - Change `if length < 30:` to `if length < 40:`
   - Change `elif length > 50:` to `elif length > 70:`

### Problem: Camera permission denied

**Solution**:
1. Check Windows camera privacy settings
2. Allow the application camera access
3. Try running as Administrator (right-click, Run as administrator)

---

## Performance Tips

1. **Resolution**: Reduce to 1024x768 if experiencing lag
2. **FPS**: The `cv2.waitKey(1)` controls frame rate (~30 FPS)
3. **Lighting**: Use well-lit environments for better detection
4. **Hand View**: Keep hands fully visible in frame for best results
5. **CPU Usage**: Close background applications to free up resources

---

## Project Author Notes

This project demonstrates:
- ✅ Real-time computer vision processing
- ✅ Hand gesture recognition and tracking
- ✅ Gesture-based user interface design
- ✅ Image processing and canvas manipulation
- ✅ Application UI/UX implementation
- ✅ Python-based machine learning integration

**Potential Enhancements**:
- Add shape recognition (auto-draw shapes)
- Implement color picker (point at colors)
- Add eraser functionality
- Implement hand pose classification
- Add multi-user support
- Create undo/redo functionality
- Add drawing effects and filters

---

## License

This project uses **MediaPipe** which is licensed under the Apache License 2.0.

---

## References

- [MediaPipe Official Documentation](https://developers.google.com/mediapipe)
- [OpenCV Documentation](https://docs.opencv.org/)
- [NumPy Documentation](https://numpy.org/doc/)

---

## Contact & Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify all dependencies are correctly installed
3. Run the diagnostic script: `python diagnose_mp.py`
4. Ensure camera and lighting conditions are optimal

---

**Last Updated**: February 2026  
**Project Version**: 1.0  
**Status**: Production Ready
