import cv2
from camera import Camera
from hand_detector import HandDetector
from sign_detector import SignDetector
from llm import LLM
import threading

import os
import sys

devnull = os.open(os.devnull, os.O_WRONLY)
os.dup2(devnull, sys.stderr.fileno())

import ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(0)

import pyautogui as pag

def display_text(frame, text, org, font = cv2.FONT_HERSHEY_DUPLEX, font_scale = 1, color = (0, 0, 255), thickness = 2):
    cv2.putText(frame, text, org, font, font_scale, color, thickness, cv2.LINE_AA)

def print_line(n):
    for _ in range(n):
        print("-", end = "")
    print()

def main():
    frame_width = 1280
    frame_height = 720
    # frame_width = 640
    # frame_height = 480
    cam = Camera(width = frame_width, height = frame_height)
    detector = HandDetector(max_num_hands = 2, frame_width = frame_width, frame_height = frame_height)
    llm = LLM()

    left_hand_map = {
        1 : "Technology",
        2 : "Sports",
        3 : "Entertainment",
        4 : "Business",
        5 : "World"
    }

    right_hand_map = {
        1 : 1,
        2 : 2,
        3 : 3,
        4 : 4,
        5 : 5
    }

    control_dict = {
        "category" : None,
        "news_count" : None,
        "category_lock" : False,
        "news_count_lock" : False,
        "master_lock" : False,
        "thread_lock" : False,
    }

    def fetch_news_thread(category, count):
        response = llm.generate_response(f"""
            Show me the top {control_dict["news_count"]} latest news in the "{control_dict["category"]}" category.
            
            Each item should be printed in this exact format:

            1. [title]
            Summary: <one sentence>

            2. [title]
            Summary: <one sentence>

            3. ...

            Do NOT include links or timestamps.
            Only include the title and a one-sentence summary.
            Print a blank line between items.
            """
        )
        print()
        print("\033c", end="")
        print_line(175)
        print(response)
        print_line(175)
        print()

        pag.hotkey("win","down")
        
        control_dict["thread_lock"] = False
        control_dict["master_lock"] = False
        control_dict["category_lock"] = False 
        control_dict["news_count_lock"] = False 
        


    while True:

        frame = cam.get_frame()
        if(frame is None):
            break

        frame = detector.detect_hands(frame)
        landmarks_dict = detector.get_landmark_dict()


        if(SignDetector.detect_left_one(landmarks_dict)):
            display_text(frame, text="LEFT 1", org = (50, 50))
            if(not control_dict["category_lock"]):
                control_dict["category"] = left_hand_map[1]
            
        elif(SignDetector.detect_left_two(landmarks_dict)):
            display_text(frame, text="LEFT 2", org = (50, 50))
            if(not control_dict["category_lock"]):
                control_dict["category"] = left_hand_map[2]
        
        elif(SignDetector.detect_left_three(landmarks_dict)):
            display_text(frame, text="LEFT 3", org = (50, 50))
            if(not control_dict["category_lock"]):
                control_dict["category"] = left_hand_map[3]
        
        elif(SignDetector.detect_left_four(landmarks_dict)):
            display_text(frame, text="LEFT 4", org = (50, 50))
            if(not control_dict["category_lock"]):
                control_dict["category"] = left_hand_map[4]
        
        elif(SignDetector.detect_left_five(landmarks_dict)):
            display_text(frame, text="LEFT 5", org = (50, 50))
            if(not control_dict["category_lock"]):
                control_dict["category"] = left_hand_map[5]
        
        elif(SignDetector.detect_left_thumbs_up(landmarks_dict)):
            display_text(frame, text="LEFT THUMBS UP", org = (50, 50))
            if(control_dict["category"]):
                control_dict["category_lock"] = True
        
        elif(SignDetector.detect_left_thumbs_down(landmarks_dict)):
            display_text(frame, text="LEFT THUMBS DOWN", org = (50, 50))
            if(not control_dict["master_lock"]):
                control_dict["category_lock"] = False
                control_dict["category"] = None

        ####################################################################################################################################
        if(SignDetector.detect_right_one(landmarks_dict)):
            display_text(frame, text="RIGHT 1", org = (frame_width - 350, 50))
            if(not control_dict["news_count_lock"]):
                control_dict["news_count"] = right_hand_map[1]
        
        elif(SignDetector.detect_right_two(landmarks_dict)):
            display_text(frame, text="RIGHT 2", org = (frame_width - 350, 50))
            if(not control_dict["news_count_lock"]):
                control_dict["news_count"] = right_hand_map[2]
        
        elif(SignDetector.detect_right_three(landmarks_dict)):
            display_text(frame, text="RIGHT 3", org = (frame_width - 350, 50))
            if(not control_dict["news_count_lock"]):
                control_dict["news_count"] = right_hand_map[3]
        
        elif(SignDetector.detect_right_four(landmarks_dict)):
            display_text(frame, text="RIGHT 4", org = (frame_width - 350, 50))
            if(not control_dict["news_count_lock"]):
                control_dict["news_count"] = right_hand_map[4]
        
        elif(SignDetector.detect_right_five(landmarks_dict)):
            display_text(frame, text="RIGHT 5", org = (frame_width - 350, 50))
            if(not control_dict["news_count_lock"]):
                control_dict["news_count"] = right_hand_map[5]
        
        elif(SignDetector.detect_right_thumbs_up(landmarks_dict)):
            display_text(frame, text="RIGHT THUMBS UP", org = (frame_width - 350, 50))
            if(control_dict["news_count"]):
                control_dict["news_count_lock"] = True
        
        elif(SignDetector.detect_right_thumbs_down(landmarks_dict)):
            display_text(frame, text="RIGHT THUMBS DOWN", org = (frame_width - 350, 50))
            if(not control_dict["master_lock"]):
                control_dict["news_count_lock"] = False
                control_dict["news_count"] = None

        ####################################################################################################################################
        
        display_text(frame, text = f"Category : {control_dict['category']}", org = (50, 100))
        if(control_dict["category_lock"]):
            display_text(frame, text = f"Locked", org = (50, 150))

        display_text(frame, text = f"Count : {control_dict['news_count']}", org = (frame_width - 350, 100))
        if(control_dict["news_count_lock"]):
            display_text(frame, text = f"Locked", org = (frame_width - 350, 150))
        
        if(control_dict["category_lock"] and control_dict["news_count_lock"]):
            
            control_dict["master_lock"] = True
            display_text(frame, text="Fetching Content, Please Wait...", org = (frame_width//2 - 250, frame_height - 50))
            if(not control_dict["thread_lock"]):
                control_dict["thread_lock"] = True
                threading.Thread(
                    target = fetch_news_thread,
                    args = (control_dict["category"], control_dict["news_count"]),
                    daemon = True, 
                ).start()

        cv2.imshow("Hand Detection", frame)

        if(cv2.waitKey(1) & 0xFF == ord('q')):
            break
    
    cam.release()

if(__name__ == "__main__"):
    main()
