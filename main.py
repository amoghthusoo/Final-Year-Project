import cv2
from camera import Camera
from hand_detector import HandDetector

def main():
    
    cam = Camera(width = 1280, height = 720)
    detector = HandDetector(max_num_hands = 2)

    while True:

        frame = cam.get_frame()
        if(frame is None):
            break

        frame = detector.detect_hands(frame)
        landmarks_dict = detector.get_landmark_dict()

        cv2.imshow("Hand Detection", frame)

        if(cv2.waitKey(1) & 0xFF == ord('q')):
            break
    
    cam.release()

if(__name__ == "__main__"):
    main()
