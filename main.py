import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


# Initialize MediaPipe Hands (Tasks API)
base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
options = vision.HandLandmarkerOptions(base_options=base_options,
                                       num_hands=2,
                                       min_hand_detection_confidence=0.8,
                                       min_hand_presence_confidence=0.8,
                                       min_tracking_confidence=0.8)
detector = vision.HandLandmarker.create_from_options(options)

# Initialize Webcam
cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

# Drawing Variables
draw_color = (255, 0, 0)  # Blue
brush_thickness = 5

canvas = None

# Smoothing Variables
prev_smooth_x, prev_smooth_y = 0, 0
smooth_factor = 0.5  # Adjust for smoothness (0.0 to 1.0, lower is smoother but more lag)

# State Variables
is_drawing = False

# Clear Button Region
CLEAR_BUTTON_X1, CLEAR_BUTTON_Y1 = 1100, 50
CLEAR_BUTTON_X2, CLEAR_BUTTON_Y2 = 1250, 100

def draw_clear_button(img):
    cv2.rectangle(img, (CLEAR_BUTTON_X1, CLEAR_BUTTON_Y1), (CLEAR_BUTTON_X2, CLEAR_BUTTON_Y2), (50, 50, 255), cv2.FILLED)
    cv2.putText(img, "CLEAR", (CLEAR_BUTTON_X1 + 15, CLEAR_BUTTON_Y1 + 35), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)

def draw_info(img, color, thickness):
    # Display current color and thickness
    font_color = (int(color[0]), int(color[1]), int(color[2])) # Ensure int tuple
    cv2.putText(img, f"Color: {color}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, font_color, 2)
    cv2.putText(img, f"Thickness: {thickness}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    cv2.putText(img, "Keys: r/g/b (color), +/- (size), s (save)", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

while True:
    success, img = cap.read()
    if not success:
        break

    # Flip image for natural interaction
    img = cv2.flip(img, 1)
    h, w, c = img.shape

    # Initialize canvas if not present
    if canvas is None:
        canvas = np.zeros((h, w, 3), np.uint8)

    # Convert BGR to RGB for MediaPipe
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Create MediaPipe Image
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)
    
    # Detect Hands
    detection_result = detector.detect(mp_image)

    # Check for hand landmarks
    if detection_result.hand_landmarks:
        for hand_landmarks in detection_result.hand_landmarks:
            # hand_landmarks is a list of NormalizedLandmark objects
            # Index 8 (Index Tip), Thumb 4 (Thumb Tip)
            if len(hand_landmarks) >= 9:
                lm_8 = hand_landmarks[8]
                lm_4 = hand_landmarks[4]
                
                x1, y1 = int(lm_8.x * w), int(lm_8.y * h)
                x2, y2 = int(lm_4.x * w), int(lm_4.y * h)

                # Draw raw points for debugging/feedback
                # cv2.circle(img, (x1, y1), 5, (255, 0, 255), cv2.FILLED)
                
                # Calculate Distance for Pinch
                length = np.hypot(x2 - x1, y2 - y1)

                # Hysteresis Logic for Stable Pinch
                # Enter drawing mode if pinch is tight (< 30)
                if length < 30:
                    is_drawing = True
                # Exit drawing mode if pinch opens wide (> 50)
                elif length > 50:
                    is_drawing = False

                # Visual Feedback for Mode
                cursor_color = (0, 255, 0) if is_drawing else (0, 0, 255) # Green if drawing, Red if hovering
                cv2.circle(img, (x1, y1), 10, cursor_color, cv2.FILLED)

                if is_drawing:
                    # Smoothing Logic (Exponential Moving Average)
                    if prev_smooth_x == 0 and prev_smooth_y == 0:
                        prev_smooth_x, prev_smooth_y = x1, y1
                    
                    # Calculate smoothed point
                    curr_smooth_x = prev_smooth_x + (x1 - prev_smooth_x) * smooth_factor
                    curr_smooth_y = prev_smooth_y + (y1 - prev_smooth_y) * smooth_factor

                    # Draw line
                    cv2.line(canvas, (int(prev_smooth_x), int(prev_smooth_y)), (int(curr_smooth_x), int(curr_smooth_y)), draw_color, brush_thickness)
                    
                    # Update previous point
                    prev_smooth_x, prev_smooth_y = curr_smooth_x, curr_smooth_y
                else:
                    prev_smooth_x, prev_smooth_y = 0, 0
                
                # Check Clear Button
                if CLEAR_BUTTON_X1 < x1 < CLEAR_BUTTON_X2 and CLEAR_BUTTON_Y1 < y1 < CLEAR_BUTTON_Y2:
                    canvas = np.zeros((h, w, 3), np.uint8)

    # Merge Canvas and Feed
    img_gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, img_inv = cv2.threshold(img_gray, 50, 255, cv2.THRESH_BINARY_INV)
    img_inv = cv2.cvtColor(img_inv, cv2.COLOR_GRAY2BGR)
    img = cv2.bitwise_and(img, img_inv)
    img = cv2.bitwise_or(img, canvas)

    # Draw UI
    draw_clear_button(img)
    draw_info(img, draw_color, brush_thickness)

    cv2.imshow("Air Drawing", img)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('r'):
        draw_color = (0, 0, 255)  # Red
    elif key == ord('g'):
        draw_color = (0, 255, 0)  # Green
    elif key == ord('b'):
        draw_color = (255, 0, 0)  # Blue
    elif key == ord('y'):
        draw_color = (0, 255, 255) # Yellow
    elif key == ord('+') or key == ord('='): # + or = key
        brush_thickness += 1
    elif key == ord('-') or key == ord('_'): # - or _ key
        brush_thickness = max(1, brush_thickness - 1)
    elif key == ord('s'):
        cv2.imwrite("air_drawing.png", canvas)
        print("Saved drawing to air_drawing.png")

cap.release()
cv2.destroyAllWindows()
