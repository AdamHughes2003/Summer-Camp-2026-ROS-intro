import cv2
import mediapipe as mp
mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands
import math
import socket #used to send Data to unity/ROS2
import numpy as np

#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.connect(('127.0.0.1', 5051)) # Sends to Linux (WSL) ROS2
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++


# ORCA = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# ORCA.connect(('127.0.0.1', 5055)) # Sends to Linux (WSL) ROS2

#Function to get joint angle 
##########################
##########################


# MY FUNCTIONS

##########################
##########################
# def DOT_prod(x,y,z,):
  
#  # SQ1 = math.sqrt(x**2 + y**2 + z**2)
#   Theta=math.acos(y / (math.sqrt((x*x + y*y + z*z))))
#   return Theta

def DOT_prod(x1, y1, z1, x2, y2, z2):
  x= x2 - x1
  y= y2 - y1
  z= z2 - z1
 # SQ1 = math.sqrt(x**2 + y**2 + z**2)
  Theta=math.acos(y / (math.sqrt((x*x + y*y + z*z))))
  return Theta


def DOT_prod_Side(x1, y1, z1, x2, y2, z2):
  # This is used for the Thumb
  x= x2 - x1
  y= y2 - y1
  z= z2 - z1
  Theta=math.acos(x/ (math.sqrt((x*x + y*y + z*z))))
  return Theta


def angle_sideways(x1, y1, z1, x2, y2, z2):
    x= x2 - x1
    y= y2 - y1
    z= z2 - z1
    angle=math.acos(x / (math.sqrt((x*x + y*y + z*z))))
    if 1.5<angle :
        angle = 1.5
    elif  angle > 2.2:
        angle = 2.2
    else:
       angle = angle
    

    return  angle
# Testing a new function -> trying to get thumb more accurate
def angle_at_joint_test(x1, y1, z1, x2, y2, z2):
    # This is used for the Thumb
    x= x2 - x1
    y= y2 - y1
    z= z2 - z1
   
    #I will do dot product to get the angle
    V=math.sqrt(x**2 + y**2 + z**2)
    # assuming the ideal case
    send_Angle = math.acos(x / V) if V != 0 else 0

    return  send_Angle
    
  
#-------------------------------------------------------------------------------------------
arrX = []
arrY = []
arrZ = []
def my_hand_function(ArrX, ArrY, ArrZ):
  data_angles = [] # this is the list of all angles in the hand 
  print("==================================")
  
  if  ArrX[5] < ArrX[17] :
    print("RIGHT HAND  \n\n")

  else :
    print("LEFT HAND \n\n ")
  print("==================================")
  
  #print("The coordinates of pointer finger of the hand are: ")

    
    
# all points for pointer finger

  #print("x=[", ArrX[0],",",ArrX[5],",",ArrX[6],",",ArrX[7],",",ArrX[8],"]")
  #print("y=[", ArrY[0],",",ArrY[5],",",ArrY[6],",",ArrY[7],",",ArrY[8],"]")
  #print("z=[", ArrZ[0],",",ArrZ[5],",",ArrZ[6],",",ArrZ[7],",",ArrZ[8],"]")
#_______________________________________________________________________
  #ANGLE OF THE JOINTS SOH CAH TOA

  # Calculate angles for each joint using Z and Y displacements
  #USING ARC TAN TO CALCULATE THE ANGLE OF THE JOINTS
  # Assuminng ideal case
  # angle of the pam
  #angle0 = math.atan2((Y_dis05) ,(Z_dis05))
  angle0=DOT_prod(ArrX[0],ArrY[0],ArrZ[0],ArrX[5],ArrY[5],ArrZ[5]) # this is the angle of the pam in radians
  data_angles.append(angle0) #(INDEX 0) Add the angle of the pam to the list of angles to send to  ros2
  # Thumb is 1 to 4
  
  angle_thumb_0_1 = angle_at_joint_test( ArrX[1], ArrY[1], ArrZ[1],ArrX[0], ArrY[0], ArrZ[0]) # this is the angle of joint 1 in radians to send to   ros2
  #angle_thumb_cmc = math.atan2(Y_dis_0_1, Z_dis_0_1) - angle0  # [1]
  angle_thumb_1_2 = angle_at_joint_test( ArrX[2], ArrY[2], ArrZ[2],ArrX[1], ArrY[1], ArrZ[1],) # this is the angle of joint 1 in radians to send to ros2
  # angle_thumb_mcp = math.atan2(Y_dis_1_2, Z_dis_1_2) - angle0  # [2]
  #angle_thumb_2_3_Yaw = angle_at_joint_test(ArrX[1])#math.atan2(Y_dis_2_3, X_dis2_3) # [3]
  angle_thumb_2_3  =angle_at_joint_test( ArrX[3], ArrY[3], ArrZ[3],ArrX[2], ArrY[2], ArrZ[2]) #math.atan2(Y_dis_2_3, Z_dis_2_3) - angle0  # [3]
  angle_thumb_3_4 =angle_at_joint_test(  ArrX[4], ArrY[4], ArrZ[4],ArrX[3], ArrY[3], ArrZ[3] )# tip joint of thumb
  
  
  
  data_angles.append(angle_thumb_1_2) # index 1
  data_angles.append(angle_thumb_2_3)   # index 2
  #data_angles.append(-math.radians(angle_thumb3)) 
  data_angles.append(angle_thumb_3_4)   # index 3  
  angle5 = DOT_prod(ArrX[5],ArrY[5],ArrZ[5],ArrX[6],ArrY[6],ArrZ[6])-angle0
  data_angles.append(angle5) # 4this is the angle of joint 5 in radians to send to  ros2

  angle6 = DOT_prod(ArrX[6],ArrY[6],ArrZ[6],ArrX[7],ArrY[7],ArrZ[7])-angle0
  data_angles.append(angle6) # 5:this is the angle of joint 6 in radians to send to  ros2
  
  angle7 = DOT_prod(ArrX[7],ArrY[7],ArrZ[7],ArrX[8],ArrY[8],ArrZ[8])-angle0
  data_angles.append(angle7) #6: this is the angle of joint 7 in radians to send to  ros2
  
  
  angle9 = DOT_prod(ArrX[9],ArrY[9],ArrZ[9],ArrX[10],ArrY[10],ArrZ[10])-angle0
  data_angles.append(angle9) #7: this is the angle of joint 9 in radians to send to  ros2
    

  angle10 = DOT_prod(ArrX[10],ArrY[10],ArrZ[10],ArrX[11],ArrY[11],ArrZ[11])-angle0
  data_angles.append(angle10) #8: this is the angle of joint 10 in radians to send to  ros2
  
  
  angle11 = DOT_prod(ArrX[11],ArrY[11],ArrZ[11],ArrX[12],ArrY[12],ArrZ[12])-angle0
  data_angles.append(angle11) #9: this is the angle of joint 11 in radians to send to  ros2
      
 
  angle13 = DOT_prod(ArrX[13],ArrY[13],ArrZ[13],ArrX[14],ArrY[14],ArrZ[14])-angle0
  data_angles.append(angle13) #10: this is the angle of joint 13 in radians to send to  ros2
  
  
  angle14 = DOT_prod(ArrX[14],ArrY[14],ArrZ[14],ArrX[15],ArrY[15],ArrZ[15])-angle0
  data_angles.append(angle14) #11: this is the angle of joint 14 in radians to send to  ros2
  
  
  angle15 = DOT_prod(ArrX[15],ArrY[15],ArrZ[15],ArrX[16],ArrY[16],ArrZ[16])-angle0
  data_angles.append(angle15) #12: this is the angle of joint 15 in radians to send to  ros2
  
  angle17 = DOT_prod(ArrX[17],ArrY[17],ArrZ[17],ArrX[18],ArrY[18],ArrZ[18])-angle0
  data_angles.append(angle17) #13: this is the angle of joint 17 in radians to send to  ros2
  
  
  angle18 = DOT_prod(ArrX[18],ArrY[18],ArrZ[18],ArrX[19],ArrY[19],ArrZ[19])-angle0
  data_angles.append(angle18) #14: this is the angle of joint 18 in radians to send to  ros2
  
    
  angle19 = DOT_prod(ArrX[19],ArrY[19],ArrZ[19],ArrX[20],ArrY[20],ArrZ[20])-angle0
  data_angles.append(angle19) #15: this is the angle of joint 19 in radians to send to  ros2
  
 
  data_angles.append(angle_thumb_0_1- math.radians(90)) #(16) this is the angle of the thumb in radians to send to unity and ros2
  data_angles.append(DOT_prod_Side(ArrX[5], ArrY[5], ArrZ[6], ArrX[6], ArrY[6], ArrZ[6])-math.radians(90)) #(17) this is the angle of the hand in radians to send to ros2
  data_angles.append(DOT_prod_Side(ArrX[9], ArrY[9], ArrZ[9], ArrX[10], ArrY[10], ArrZ[10])-math.radians(90)) #(18) this is the angle of the hand in radians to send to ros2
  data_angles.append(DOT_prod_Side(ArrX[13], ArrY[13], ArrZ[13], ArrX[14], ArrY[14], ArrZ[14])-math.radians(90)) #(19) this is the angle of the hand in radians to send to  ros2
  data_angles.append(DOT_prod_Side(ArrX[17], ArrY[17], ArrZ[17], ArrX[18], ArrY[18], ArrZ[18])-math.radians(90)) #(20) this is the angle of the hand in radians to send to  ros2

  # Calculate the wrist YAW angle 
  # angle_wrist_yaw = math.atan2(ArrY[17] - ArrY[5], ArrX[17] - ArrX[5])  # Calculate the wrist yaw angle in radians
  # data_angles.append(angle_wrist_yaw)  # (21)
  #CODE below works smooth no negative Angles Though------------------------------------
  angle_wrist_yaw = DOT_prod_Side(ArrX[5], ArrY[5], ArrZ[5],ArrX[17], ArrY[17], ArrZ[17]) # this is the angle of the wrist yaw in radians to send to unity and ros2
  data_angles.append(angle_wrist_yaw) #(21) this is the angle of the wrist yaw in radians to send to unity and ros2
  


  
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

  # this is the data that will be sent to ros2

  # SENDING DATA TO ROS2 joint state publisher
  #server.send(str.encode(str(data_angles))) # this is the list of all the joint agles and is sent to ROS2 joint state publisher
  import json
  server.send((json.dumps(data_angles) + "\n").encode())
  

  #ORCA.send(str.encode(str(data_angles))) # this is the list of all coordinates to orca hand as well 

#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

#AGLE OF THE JOINTS SOH CAH TOA

  ArrX.clear()
  ArrY.clear()
  ArrZ.clear()
#-------------------------------------------------------------------------------------------



# For webcam input:
width, height = 1280, 720
#cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture("/home/e208-2026/SummerCamp/TestCase2.mp4")# For Video input


cap.set(3, width)#for unity 
cap.set(4, height)#fot unnity
# TESTING UNITY COMMUNivation from this code...
#sock= socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # UDP
#serverAddressPort = ("127.0.0.1", 5051) # PLACE HOLDER -->>>>IP and Port of the Unity Server 



#SIDE NOTE LOOK INTO ->>>>> Gimbal lock  ->  Work with matrixcies



with mp_hands.Hands(
    min_detection_confidence=0.9,
    min_tracking_confidence=0.9) as hands:
  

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
    data=[]

    if results.multi_hand_landmarks:
      for hand_landmarks in results.multi_hand_landmarks:
        # Here is How to Get All the Coordinates
        for ids, landmrk in enumerate(hand_landmarks.landmark):
            # print(ids, landmrk)
            cx, cy, cz = landmrk.x , landmrk.y, landmrk.z
            arrX.append(cx)
            arrY.append(height - cy)
            arrZ.append(cz)
            #print(cx, cy)
            #print (ids, cx, cy, cz)
            data.extend([cx*width,height-(cy*height), cz]) # this is the list of all coordinates of the hand in the format [x0, y0, z0, x1, y1, z1, ..., x20, y20, z20]


        
        mp_drawing.draw_landmarks(
            image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
        print("------------------------------" )
#-------------------------------------------------------------------------------------------
      # unity communication CODE
      print("Data = ", data)  # Print the list of coordinates 
      # Send data to Unity
      #sock.sendto(str.encode(str(data_angles)), serverAddressPort)
      

      my_hand_function(arrX, arrY, arrZ) # call my function


      #print("y=[", arrY[0],",",arrY[5],",",arrY[6],",",arrY[7],",",arrY[8],"]")
      #print("z=[", arrZ[0],",",arrZ[5],",",arrZ[6],",",arrZ[7],",",arrZ[8],"]")


      
      # Clears the arrays before the next loop to store new coordinates
      arrX.clear()
      arrY.clear()
      arrZ.clear()
#-------------------------------------------------------------------------------------------

    cv2.imshow('MediaPipe Hands', image)
    
    if cv2.waitKey(1) & 0xFF == 27:
      break
cap.release()

