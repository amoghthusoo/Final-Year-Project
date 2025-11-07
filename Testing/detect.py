import cv2
import mediapipe as mp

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
    max_num_hands = 2,            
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

        landmark_style = mp_drawing.DrawingSpec(color = (255, 255, 255), thickness = 2, circle_radius = 2)
        connection_style = mp_drawing.DrawingSpec(color = (127, 0, 255), thickness = 2)

        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    frame,             
                    hand_landmarks,      
                    mp_hands.HAND_CONNECTIONS,
                    landmark_drawing_spec = landmark_style,
                    connection_drawing_spec = connection_style
                )

        cv2.imshow("Hand Detection", frame)


        if(cv2.waitKey(1) & 0xFF == ord('q')):
            break

cap.release()
cv2.destroyAllWindows()