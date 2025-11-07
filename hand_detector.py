import cv2
import mediapipe as mp

class HandDetector:

    def __init__(self, static_image_mode = False, max_num_hands = 2, min_detection_confidence = 0.5, min_tracking_confidence = 0.5, frame_width = 1280, frame_height = 720):

        self.frame_width = frame_width
        self.frame_height = frame_height
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode = static_image_mode,
            max_num_hands = max_num_hands,
            min_detection_confidence = min_detection_confidence,
            min_tracking_confidence = min_tracking_confidence
        )
        self.mp_drawing = mp.solutions.drawing_utils

    def detect_hands(self, frame, draw = True):
        
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(rgb_frame)

        landmark_style = self.mp_drawing.DrawingSpec(color = (255, 255, 255), thickness = 2, circle_radius = 2)
        connection_style = self.mp_drawing.DrawingSpec(color = (127, 0, 255), thickness = 2)

        if(self.results.multi_hand_landmarks and draw):
            for hand_landmarks in self.results.multi_hand_landmarks:
                self.mp_drawing.draw_landmarks( frame,
                                                hand_landmarks, 
                                                self.mp_hands.HAND_CONNECTIONS,
                                                landmark_drawing_spec = landmark_style,
                                                connection_drawing_spec = connection_style
                                            )
        
        return frame

    def get_landmark_dict(self):
        
        pos = [
            "w", 
            "tb", "tl", "tm", "tt",
            "ib", "il", "im", "it",
            "mb", "ml", "mm", "mt",
            "rb", "rl", "rm", "rt",
            "pb", "pl", "pm", "pt"
        ]

        landmark_dict = {
            "left" : {lm : None for lm in pos},
            "right" : {lm : None for lm in pos}    
        }

        if(self.results.multi_hand_landmarks):
            for i, hand in enumerate(self.results.multi_handedness):

                h = hand.classification[0].label.lower()
                land_marks = self.results.multi_hand_landmarks[i]

                for j, land_mark in enumerate(land_marks.landmark):
                    landmark_dict[h][pos[j]] = (
                                                int(land_mark.x * self.frame_width), 
                                                int(land_mark.y * self.frame_height), 
                                                land_mark.z
                                            )

        return landmark_dict


