

import cv2 # type: ignore
import mediapipe as mp # type: ignore
import numpy as np # type: ignore
import math
import subprocess
import os

def set_volume(value):
    """Set system volume on Mac (0.0 to 1.0)"""
    vol_percent = int(value * 100)
    vol_percent = max(0, min(100, vol_percent))
    os.system(f"osascript -e 'set volume output volume {vol_percent}'")

print("=" * 50)
print("🎮 HAND GESTURE VOLUME CONTROLLER")
print("=" * 50)
print("\nInitializing...")

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)
mp_drawing = mp.solutions.drawing_utils
print("✓ MediaPipe ready")

# Initialize webcam
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ Cannot open webcam!")
    exit()
    
cap.set(3, 640)  # width
cap.set(4, 480)  # height
print("✓ Webcam ready")

print("\n📖 INSTRUCTIONS:")
print("   • Show your hand to the camera")
print("   • Bring thumb and index finger together → Volume DOWN")
print("   • Spread them apart → Volume UP")
print("   • Press 'Q' to quit")
print("   • Press 'R' to reset volume to 50%")
print("\n⚠️  If volume doesn't change, grant permission:")
print("   System Settings → Privacy & Security → Accessibility")
print("   Add and enable Terminal\n")

# Smoothing variables
smooth_volume = 0.5

def get_distance(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

print("🎬 Starting camera... Press 'Q' to quit\n")

while True:
    success, img = cap.read()
    if not success:
        continue
    
    # Flip image horizontally
    img = cv2.flip(img, 1)
    
    # Convert BGR to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Process the image
    results = hands.process(img_rgb)
    
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Get image dimensions
            h, w, _ = img.shape
            
            # Get coordinates
            thumb = hand_landmarks.landmark[4]
            index = hand_landmarks.landmark[8]
            
            thumb_x, thumb_y = int(thumb.x * w), int(thumb.y * h)
            index_x, index_y = int(index.x * w), int(index.y * h)
            
            # Calculate distance
            distance = get_distance((thumb_x, thumb_y), (index_x, index_y))
            
            # Convert distance to volume (0 to 1)
            min_dist, max_dist = 20, 150
            volume = np.interp(distance, [min_dist, max_dist], [0, 1])
            volume = np.clip(volume, 0, 1)
            
            # Smooth the volume changes
            smooth_volume = 0.85 * smooth_volume + 0.15 * volume
            
            # Set volume
            set_volume(smooth_volume)
            
            # Draw visual elements
            # Fingertip circles
            cv2.circle(img, (thumb_x, thumb_y), 10, (0, 255, 0), cv2.FILLED)
            cv2.circle(img, (index_x, index_y), 10, (0, 255, 0), cv2.FILLED)
            
            # Line between fingers
            cv2.line(img, (thumb_x, thumb_y), (index_x, index_y), (255, 0, 0), 3)
            
            # Draw all landmarks
            mp_drawing.draw_landmarks(
                img, 
                hand_landmarks, 
                mp_hands.HAND_CONNECTIONS,
                mp_drawing.DrawingSpec((0, 0, 255), 2, 2),
                mp_drawing.DrawingSpec((0, 255, 0), 2, 2)
            )
            
            # Display text
            cv2.putText(img, f'Volume: {int(smooth_volume * 100)}%', (10, 100),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(img, f'Distance: {int(distance)}px', (10, 140),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 2)
            
            # Volume bar
            cv2.rectangle(img, (50, 200), (85, 400), (255, 255, 255), 2)
            bar_height = int(smooth_volume * 200)
            cv2.rectangle(img, (50, 400 - bar_height), (85, 400), (0, 255, 0), cv2.FILLED)
    
    # Instructions on screen
    cv2.putText(img, 'Press Q to quit | R to reset', (10, 30),
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Show the frame
    cv2.imshow('Hand Gesture Volume Controller', img)
    
    # Handle keys
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('r'):
        smooth_volume = 0.5
        set_volume(0.5)
        print("✓ Volume reset to 50%")

# Cleanup
cap.release()
cv2.destroyAllWindows()
print("\n✅ Program closed successfully!")
