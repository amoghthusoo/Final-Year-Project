import cv2
from camera import Camera
from hand_detector import HandDetector
from sign_detector import SignDetector

def display_text(frame, text, org, font = cv2.FONT_HERSHEY_DUPLEX, font_scale = 1, color = (0, 0, 255), thickness = 2):

    cv2.putText(frame, text, org, font, font_scale, color, thickness, cv2.LINE_AA)

def main():
    frame_width = 1280
    frame_height = 720
    # frame_width = 640
    # frame_height = 480
    cam = Camera(width = frame_width, height = frame_height)
    detector = HandDetector(max_num_hands = 2, frame_width = frame_width, frame_height = frame_height)

    while True:

        frame = cam.get_frame()
        if(frame is None):
            break

        frame = detector.detect_hands(frame)
        landmarks_dict = detector.get_landmark_dict()


        if(SignDetector.detect_left_one(landmarks_dict)):
            display_text(frame, text="LEFT 1", org = (50, 50))

        elif(SignDetector.detect_left_two(landmarks_dict)):
            display_text(frame, text="LEFT 2", org = (50, 50))
        
        elif(SignDetector.detect_left_three(landmarks_dict)):
            display_text(frame, text="LEFT 3", org = (50, 50))
        
        elif(SignDetector.detect_left_four(landmarks_dict)):
            display_text(frame, text="LEFT 4", org = (50, 50))
        
        elif(SignDetector.detect_left_five(landmarks_dict)):
            display_text(frame, text="LEFT 5", org = (50, 50))
        

        if(SignDetector.detect_right_one(landmarks_dict)):
            display_text(frame, text="RIGHT 1", org = (frame_width - 200, 50))
        
        elif(SignDetector.detect_right_two(landmarks_dict)):
            display_text(frame, text="RIGHT 2", org = (frame_width - 200, 50))
        
        elif(SignDetector.detect_right_three(landmarks_dict)):
            display_text(frame, text="RIGHT 3", org = (frame_width - 200, 50))
        
        elif(SignDetector.detect_right_four(landmarks_dict)):
            display_text(frame, text="RIGHT 4", org = (frame_width - 200, 50))
        
        elif(SignDetector.detect_right_five(landmarks_dict)):
            display_text(frame, text="RIGHT 5", org = (frame_width - 200, 50))

        cv2.imshow("Hand Detection", frame)

        if(cv2.waitKey(1) & 0xFF == ord('q')):
            break
    
    cam.release()

if(__name__ == "__main__"):
    main()
