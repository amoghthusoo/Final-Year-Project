import cv2
import mediapipe as mp

def calculate_distance(x1, y1, z1, x2, y2, z2):
    
    distance = (((x2 - x1) ** 2) + ((y2 - y1) ** 2) + ((z2 - z1) ** 2)) ** 0.5
    return distance


mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils


cap = cv2.VideoCapture(0)
# w = 640
# h = 480 
w = 1280
h = 720
cap.set(cv2.CAP_PROP_FRAME_WIDTH, w)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, h)

with mp_hands.Hands(
    static_image_mode = False,      
    max_num_hands = 1,              
    min_detection_confidence = 0.5, 
    min_tracking_confidence = 0.5   
) as hands:

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        
        frame = cv2.flip(frame, 1) 

        
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        
        result = hands.process(rgb_frame)


        try:
            thumb_tip = result.multi_hand_landmarks[0].landmark[4]
            index_tip = result.multi_hand_landmarks[0].landmark[8]

            hand = result.multi_handedness[0].classification[0].label
            # print(hand)
            dist = calculate_distance(thumb_tip.x, thumb_tip.y, thumb_tip.z, index_tip.x, index_tip.y, index_tip.z)
            print(dist)

            thumb_x, thumb_y = int(thumb_tip.x * w), int(thumb_tip.y * h)
            index_x, index_y = int(index_tip.x * w), int(index_tip.y * h)

            cv2.line(frame, (thumb_x, thumb_y), (index_x, index_y), (0, 255, 0), 2)
            
        except:
            pass

        landmark_style = mp_drawing.DrawingSpec(color = (255, 255, 255), thickness = 2, circle_radius = 2)
        connection_style = mp_drawing.DrawingSpec(color = (127, 0, 255), thickness = 2)

        # Draw the hand landmarks
        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    frame,                
                    hand_landmarks,      
                    mp_hands.HAND_CONNECTIONS, 
                    landmark_drawing_spec = landmark_style,
                    connection_drawing_spec = connection_style
                )


        # Show the frame
        cv2.imshow("Hand Detection", frame)

        # Exit on pressing 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()