import cv2
import mediapipe as mp
import math
import numpy as np

mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

def DOT_prod(x1, y1, z1, x2, y2, z2):
    x = x2 - x1
    y = y2 - y1
    z = z2 - z1
    Theta = math.acos(y / (math.sqrt((x*x + y*y + z*z))))
    return Theta

# --- LOAD IMAGES ---
emoji_path = "/home/e208-2026/Downloads/nerd-emoji.gif"
emoji = cv2.imread(emoji_path, cv2.IMREAD_UNCHANGED)
if emoji is None:
    print(f"Warning: Could not load image from {emoji_path}.")

# UPDATED: Path changed to the absolute-cinema image
two_hands_img_path = "/home/e208-2026/Downloads/absolute-cinema-cinema.png"  
two_hands_img = cv2.imread(two_hands_img_path, cv2.IMREAD_UNCHANGED)
if two_hands_img is None:
    print(f"Warning: Could not load two-hands overlay image from {two_hands_img_path}.")

# For webcam/video input:
width, height = 1280, 720
cap = cv2.VideoCapture(0)
cap.set(3, width)
cap.set(4, height)

with mp_hands.Hands(
    min_detection_confidence=0.9,
    min_tracking_confidence=0.5,
    max_num_hands=2) as hands: # Ensure max_num_hands is at least 2
  
    while cap.isOpened():
        success, image = cap.read()
        if not success:
            print("End of video file or empty camera frame.")
            break 

        image = cv2.cvtColor(cv2.flip(image, 1), cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        results = hands.process(image)
        image_height, image_width, _ = image.shape
        
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        
        if results.multi_hand_landmarks:
            # --- Check if exactly 2 hands are detected ---
            if len(results.multi_hand_landmarks) == 2 and two_hands_img is not None:
                # Resize the two-hands image to fit a corner of the screen (e.g., 150x150)
                th_size = (500, 500)
                th_resized = cv2.resize(two_hands_img, th_size)
                
                # Place it at the top-left corner (y: 10 to 160, x: 10 to 160)
                ty, tx = 50, 400
                
                # Alpha blending for transparency if the image has an alpha channel
                if th_resized.shape[2] == 4:
                    alpha_th = th_resized[:, :, 3] / 255.0
                    for c in range(3):
                        image[ty:ty+th_size[1], tx:tx+th_size[0], c] = (
                            alpha_th * th_resized[:, :, c] + 
                            (1.0 - alpha_th) * image[ty:ty+th_size[1], tx:tx+th_size[0], c]
                        )
                else:
                    image[ty:ty+th_size[1], tx:tx+th_size[0]] = th_resized[:, :, :3]

            # Process individual hand landmarks
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                
                lmList = []
                for id, lm in enumerate(hand_landmarks.landmark):
                    cx, cy = int(lm.x * image_width), int(lm.y * image_height)
                    lmList.append([id, cx, cy])
                    
                    if id == 9:
                        if emoji is not None:
                            emoji_size = (1, 1)
                            emoji_resized = cv2.resize(emoji, emoji_size)
                            ex, ey = cx + 5, cy + 5
                            
                            if 0 <= ey < image_height - emoji_size[1] and 0 <= ex < image_width - emoji_size[0]:
                                if emoji_resized.shape[2] == 4:
                                    alpha = emoji_resized[:, :, 3] / 255.0
                                    for c in range(3):
                                        image[ey:ey+emoji_size[1], ex:ex+emoji_size[0], c] = (
                                            alpha * emoji_resized[:, :, c] + 
                                            (1.0 - alpha) * image[ey:ey+emoji_size[1], ex:ex+emoji_size[0], c]
                                        )
                                else:
                                    image[ey:ey+emoji_size[1], ex:ex+emoji_size[0]] = emoji_resized[:, :, :3]
                        else:
                            cv2.putText(image, str(id), (cx + 10, cy + 10), 
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                
        cv2.imshow('MediaPipe Hands', image)
        
        if cv2.waitKey(1) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()
