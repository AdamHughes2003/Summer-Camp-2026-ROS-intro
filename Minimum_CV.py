import cv2
import mediapipe as mp
mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands
import math
import numpy as np

#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.connect(('127.0.0.1', 5051)) # Sends to Linux (WSL) ROS2
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++


def DOT_prod(x1, y1, z1, x2, y2, z2):
  x= x2 - x1
  y= y2 - y1
  z= z2 - z1

  Theta=math.acos(y / (math.sqrt((x*x + y*y + z*z))))
  return Theta
#================================================================================================
arrX = []
arrY = []
arrZ = []
def my_hand_function(ArrX, ArrY, ArrZ):
  data_angles = [] # this is the list of all angles in the hand 
  # ANGLE of palm
  angle0=DOT_prod(ArrX[0],ArrY[0],ArrZ[0],ArrX[5],ArrY[5],ArrZ[5]) # this is the angle of the pam in radians
  data_angles.append(angle0) #(INDEX 0) Add the angle of the pam to the list of angles to send to  ros2
  angle5 = DOT_prod(ArrX[5],ArrY[5],ArrZ[5],ArrX[6],ArrY[6],ArrZ[6])-angle0
  data_angles.append(angle5) # 4this is the angle of joint 5 in radians to send to  ros2





#======================================================

# For webcam/video input:
width, height = 1280, 720
#cap = cv2.VideoCapture(0)# For the WEBCAM input
cap = cv2.VideoCapture("C:\\Users\\dog20\\OneDrive\\Pictures\\Camera Roll\\WIN_20260616_12_26_12_Pro.mp4")# For Video input
cap.set(3, width)
cap.set(4, height)


with mp_hands.Hands(
    min_detection_confidence=0.9,
    min_tracking_confidence=0.5) as hands:
  

  while cap.isOpened():
    success, image = cap.read()
    if not success:
      print("Ignoring empty camera frame.")
      # If loading a video, use 'break' instead of 'continue'.
      continue

    # Flip the image horizontally for a later selfie-view display, and convert
    # the BGR image to RGB.
    image = cv2.cvtColor(cv2.flip(image, 1), cv2.COLOR_BGR2RGB)
    # To improve performance, optionally mark the image as not writeable to
    # pass by reference.
    image.flags.writeable = False
    results = hands.process(image)
    image_height, image_width, _ = image.shape
    # Draw the hand annotations on the image.
    image.flags.writeable = True
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    #+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    data=[]
    if results.multi_hand_landmarks:
      for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            # lmList = hand["lmList"]  # List of 21 Landmark points
            # print(lmList)    
            for ids, landmrk in enumerate(hand_landmarks.landmark):
                #print(ids, landmrk)
                cx, cy, cz = landmrk.x , landmrk.y, landmrk.z
                arrX.append(cx)
                arrY.append(height - cy)
                arrZ.append(cz)
                #print(cx, cy)
                #print (ids, cx, cy, cz)
                data.extend([cx*width,height-(cy*height), cz]) # this is the list of all coordinates of the hand in the format [x0, y0, z0, x1, y1, z1, ..., x20, y20, z20]
        #+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++


    cv2.imshow('MediaPipe Hands', image)
    
    if cv2.waitKey(1) & 0xFF == 27:
      break
cap.release()

