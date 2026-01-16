from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.graphics.texture import Texture
from kivy.clock import Clock

import cv2
from camera import Camera
from hand_detector import HandDetector
from sign_detector import SignDetector
from llm import LLM
import pyautogui as pag
import threading


DEBUG = True

Window.fullscreen = "auto"

UI = """

MDScreenManager:
    
    MDScreen:
        
        name : "home"

        MDNavigationLayout:

            MDScreenManager:
                
                MDScreen:

                    MDBoxLayout:

                        orientation : "vertical"
                        spacing : "0dp"

                        MDTopAppBar:

                            id : home_screen_top_app_bar
                            title : "Touchless"
                            anchor_title : "left"
                            left_action_items : [["menu", lambda x: nav_drawer.set_state("open")]]
                            md_bg_color : app.theme_color_dark
                            elevation : 0

                        MDBottomNavigation:
                            id : bottom_nav
                            panel_color : app.theme_color_dark
                            text_color_normal: (0.99, 0.99, 0.99, 0.4)
                            text_color_active : (0.99, 0.99, 0.99, 1)

                            MDBottomNavigationItem:
                                id : news
                                name: "news"
                                text: "News"
                                icon: "newspaper"
                                
                                # Entire New Screen
                                MDBoxLayout:
                                    orientation : "horizontal"
                                    spacing : "5dp"
                                    padding : "5dp"
                                    # md_bg_color : [1, 0, 0, 1]

                                    # Left Panel
                                    MDBoxLayout:
                                        orientation : "vertical"
                                        spacing : "5dp"
                                        padding : "5dp"
                                        size_hint : (0.7, 1)
                                        md_bg_color : app.theme_color_light
                                        
                                        # Camera
                                        MDBoxLayout:
                                            orientation : "vertical"
                                            spacing : "0dp"
                                            padding : "0dp"
                                            size_hint : (1, 0.8)
                                            # md_bg_color : [0, 0, 0, 1]
                                            
                                            Image:
                                                id : camera
                                                source : "assets/images/camera_off.png"
                                                fit_mode : "cover"

                                        # Gesture Information
                                        MDBoxLayout:
                                            orientation : "vertical"
                                            spacing : "0dp"
                                            padding : "0dp"
                                            # md_bg_color : [1, 1, 1, 1]
                                            
                                            # Camera On/Off
                                            MDBoxLayout:
                                                orientation : "horizontal"
                                                spacing : "0dp"
                                                padding : "0dp"
                                                size_hint : (1, 0.5)
                                                # md_bg_color : [1, 0, 0, 1]

                                                # Label
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    size_hint : (0.5, 1)
                                                    # md_bg_color : [1, 1, 0, 1]

                                                    MDCard:
                                                        md_bg_color : app.theme_color_dark

                                                        MDLabel:
                                                            text : "Enable Camera"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                                            
                                                # Switch
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    # md_bg_color : [0, 1, 1, 1]
                                                

                                                    MDSwitch:
                                                        id : camera_switch
                                                        active : False
                                                        icon_active : "check"
                                                        icon_active_color : app.theme_color_dark
                                                        
                                                        # icon_inactive : "close"
                                                        # icon_inactive_color : "white"
                                                        
                                                        track_color_inactive : [230/255, 224/255, 233/255, 1]
                                                        track_color_active : app.theme_color_dark
                                                        
                                                        thumb_color_inactive : [121/255, 116/255, 126/255, 1]
                                                        thumb_color_active : "white"
                                                        pos_hint : {"center_x" : 0, "center_y" : 0.4}

                                                        on_active : app.camera_switch()
                                            
                                            # Category
                                            MDBoxLayout:
                                                orientation : "horizontal"
                                                spacing : "0dp"
                                                padding : "0dp"
                                                size_hint : (1, 0.5)
                                                # md_bg_color : [0, 1, 0, 1]

                                                # Label
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    size_hint : (0.5, 1)
                                                    # md_bg_color : [1, 0, 1, 1]

                                                    MDCard:
                                                        padding : "5dp"
                                                        md_bg_color : app.theme_color_dark

                                                        MDLabel:
                                                            text : "Category"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                                
                                                # Current Category
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    # md_bg_color : [0.5, 0, 0.5, 1]

                                                    MDCard:
                                                        padding : "5dp"
                                                        md_bg_color : app.theme_color_dark

                                                        MDLabel:
                                                            text : "Entertainment"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                            
                                            # Count
                                            MDBoxLayout:
                                                orientation : "horizontal"
                                                spacing : "0dp"
                                                padding : "0dp"
                                                size_hint : (1, 0.5)
                                                # md_bg_color : [0, 0, 1, 1]
                                                
                                                # Label
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    size_hint : (0.5, 1)
                                                    # md_bg_color : [1, 0, 0, 1]

                                                    MDCard:
                                                        padding : "5dp"
                                                        md_bg_color : app.theme_color_dark

                                                        MDLabel:
                                                            text : "Count"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                                
                                                # Current Count
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    # md_bg_color : [0, 1, 0, 1]

                                                    MDCard:
                                                        padding : "5dp"
                                                        md_bg_color : app.theme_color_dark

                                                        MDLabel:
                                                            text : "0"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True

                                            MDBoxLayout:
                                                # md_bg_color : [0, 0.5, 0.5, 1]

                                    # Right Panel
                                    MDBoxLayout:
                                        orientation : "vertical"
                                        spacing : "0dp"
                                        padding : "0dp"
                                        md_bg_color : app.theme_color_light

                            MDBottomNavigationItem:
                                id : gesture
                                name: "gesture"
                                text: "Gesture"
                                icon: "gesture"
                                
                                MDLabel:
                                    text : "Gestures coming soon!"
                                    halign : "center"
                                    bold : True

            MDNavigationDrawer:

                id: nav_drawer
                radius: (0, 16, 16, 0)

                MDNavigationDrawerMenu:

                    MDNavigationDrawerHeader:
                        title: "Touchless"
                        title_color: "#4a4939"
                        # text: "Header text"
                        spacing: "4dp"
                        padding: "12dp", 0, 0, "32dp"

                    MDNavigationDrawerLabel:
                        text: "Tools"

                    MDNavigationDrawerItem:
                        icon: "newspaper"
                        text: "News"
                        text_color : [0, 0, 0, 1]   
                        icon_color : app.theme_color_dark
                        focus_color: app.theme_color_light
                        selected_color: app.theme_color_dark

                    MDNavigationDrawerItem:
                        icon: "gesture"
                        text: "Gesture"
                        text_color : [0, 0, 0, 1]
                        icon_color : app.theme_color_dark
                        focus_color: app.theme_color_light
                        selected_color: app.theme_color_dark

                    MDNavigationDrawerDivider:

                    MDNavigationDrawerItem:
                        icon: "cog"
                        text: "Settings"
                        text_color : [0, 0, 0, 1]
                        icon_color : app.theme_color_dark
                        focus_color: app.theme_color_light
                        selected_color: app.theme_color_dark

                    MDNavigationDrawerItem:
                        icon: "help-circle-outline"
                        text: "Help & Support"
                        text_color : [0, 0, 0, 1]
                        icon_color : app.theme_color_dark
                        focus_color: app.theme_color_light
                        selected_color: app.theme_color_dark

                    MDNavigationDrawerDivider:

                    MDNavigationDrawerItem:
                        icon: "logout"
                        text: "Logout"
                        text_color : [0.7, 0, 0, 1]
                        icon_color : [0.7, 0, 0, 1]
                        focus_color: app.theme_color_light
                        selected_color: [1, 0, 0, 1]
        
"""

class App(MDApp):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        self.theme_color_dark = [83/255, 58/255, 147/255, 255/255]
        self.theme_color_light = [226/255, 213/255, 246/255, 255/255]
        # self.theme_font = FONT

        self.frame_width = 1280
        self.frame_height = 720
        self.cam = Camera(width = self.frame_width, height = self.frame_height)
        
        self.detector = HandDetector(max_num_hands = 2, frame_width = self.frame_width, frame_height = self.frame_height)
        self.llm = LLM()

        # black_data = b'\x00' * (self.frame_width * self.frame_height * 3)
        # self.black_texture = Texture.create(size=(self.frame_width, self.frame_height), colorfmt='bgr')
        # self.black_texture.blit_buffer(black_data, colorfmt='bgr', bufferfmt='ubyte')

        self.left_hand_map = {
            1 : "Technology",
            2 : "Sports",
            3 : "Entertainment",
            4 : "Business",
            5 : "World"
        }

        self.right_hand_map = {
            1 : 1,
            2 : 2,
            3 : 3,
            4 : 4,
            5 : 5
        }

        self.control_dict = {
            "category" : None,
            "news_count" : None,
            "category_lock" : False,
            "news_count_lock" : False,
            "master_lock" : False,
            "thread_lock" : False,
        }

        try:
            _ = self.cam.get_frame()
            print("[INFO] Camera pre-initialized")
        except Exception as e:
            print(f"[WARNING] Camera pre-init failed: {e}")

    def print_line(self, n):
        for _ in range(n):
            print("-", end = "")
        print()
            

    def display_text(self, frame, text, org, font = cv2.FONT_HERSHEY_DUPLEX, font_scale = 1, color = (0, 0, 255), thickness = 2):
        cv2.putText(frame, text, org, font, font_scale, color, thickness, cv2.LINE_AA)        

    def fetch_news_thread(self, category, count):
        response = self.llm.generate_response(f"""
            Show me the top {self.control_dict["news_count"]} latest news in the "{self.control_dict["category"]}" category from India.
            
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
        self.print_line(175)
        print(response)
        self.print_line(175)
        print()

        pag.hotkey("win","down")
        
        self.control_dict["thread_lock"] = False
        self.control_dict["master_lock"] = False
        self.control_dict["category_lock"] = False 
        self.control_dict["news_count_lock"] = False

    
    def load_image(self, dt):
        
        frame = self.cam.get_frame()

        frame = self.detector.detect_hands(frame)
        landmarks_dict = self.detector.get_landmark_dict()

        if(SignDetector.detect_left_one(landmarks_dict)):
            self.display_text(frame, text="LEFT 1", org = (50, 50))
            if(not self.control_dict["category_lock"]):
                self.control_dict["category"] = self.left_hand_map[1]
            
        elif(SignDetector.detect_left_two(landmarks_dict)):
            self.display_text(frame, text="LEFT 2", org = (50, 50))
            if(not self.control_dict["category_lock"]):
                self.control_dict["category"] = self.left_hand_map[2]
        
        elif(SignDetector.detect_left_three(landmarks_dict)):
            self.display_text(frame, text="LEFT 3", org = (50, 50))
            if(not self.control_dict["category_lock"]):
                self.control_dict["category"] = self.left_hand_map[3]
        
        elif(SignDetector.detect_left_four(landmarks_dict)):
            self.display_text(frame, text="LEFT 4", org = (50, 50))
            if(not self.control_dict["category_lock"]):
                self.control_dict["category"] = self.left_hand_map[4]
        
        elif(SignDetector.detect_left_five(landmarks_dict)):
            self.display_text(frame, text="LEFT 5", org = (50, 50))
            if(not self.control_dict["category_lock"]):
                self.control_dict["category"] = self.left_hand_map[5]
        
        elif(SignDetector.detect_left_thumbs_up(landmarks_dict)):
            self.display_text(frame, text="LEFT THUMBS UP", org = (50, 50))
            if(self.control_dict["category"]):
                self.control_dict["category_lock"] = True
        
        elif(SignDetector.detect_left_thumbs_down(landmarks_dict)):
            self.display_text(frame, text="LEFT THUMBS DOWN", org = (50, 50))
            if(not self.control_dict["master_lock"]):
                self.control_dict["category_lock"] = False

        ####################################################################################################################################
        if(SignDetector.detect_right_one(landmarks_dict)):
            self.display_text(frame, text="RIGHT 1", org = (self.frame_width - 350, 50))
            if(not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[1]
        
        elif(SignDetector.detect_right_two(landmarks_dict)):
            self.display_text(frame, text="RIGHT 2", org = (self.frame_width - 350, 50))
            if(not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[2]
        
        elif(SignDetector.detect_right_three(landmarks_dict)):
            self.display_text(frame, text="RIGHT 3", org = (self.frame_width - 350, 50))
            if(not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[3]
        
        elif(SignDetector.detect_right_four(landmarks_dict)):
            self.display_text(frame, text="RIGHT 4", org = (self.frame_width - 350, 50))
            if(not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[4]
        
        elif(SignDetector.detect_right_five(landmarks_dict)):
            self.display_text(frame, text="RIGHT 5", org = (self.frame_width - 350, 50))
            if(not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[5]
        
        elif(SignDetector.detect_right_thumbs_up(landmarks_dict)):
            self.display_text(frame, text="RIGHT THUMBS UP", org = (self.frame_width - 350, 50))
            if(self.control_dict["news_count"]):
                self.control_dict["news_count_lock"] = True
        
        elif(SignDetector.detect_right_thumbs_down(landmarks_dict)):
            self.display_text(frame, text="RIGHT THUMBS DOWN", org = (self.frame_width - 350, 50))
            if(not self.control_dict["master_lock"]):
                self.control_dict["news_count_lock"] = False

        ####################################################################################################################################
        
        self.display_text(frame, text = f"Category : {self.control_dict['category']}", org = (50, 100))
        if(self.control_dict["category_lock"]):
            self.display_text(frame, text = f"Locked", org = (50, 150))

        self.display_text(frame, text = f"Count : {self.control_dict['news_count']}", org = (self.frame_width - 350, 100))
        if(self.control_dict["news_count_lock"]):
            self.display_text(frame, text = f"Locked", org = (self.frame_width - 350, 150))
        
        if(self.control_dict["category_lock"] and self.control_dict["news_count_lock"]):
            
            self.control_dict["master_lock"] = True
            self.display_text(frame, text="Fetching Content, Please Wait...", org = (self.frame_width//2 - 250, self.frame_height - 50))
            if(not self.control_dict["thread_lock"]):
                self.control_dict["thread_lock"] = True
                threading.Thread(
                    target = self.fetch_news_thread,
                    args = (self.control_dict["category"], self.control_dict["news_count"]),
                    daemon = True, 
                ).start()

        
        buffer = cv2.flip(frame, 0).tostring()
        texture = Texture.create(size = (frame.shape[1], frame.shape[0]), colorfmt = "bgr")
        texture.blit_buffer(buffer, colorfmt = "bgr", bufferfmt = "ubyte")
        self.root.ids.camera.texture = texture
    
    def camera_switch(self):
        
        if(self.root.ids.camera_switch.active):
            self.load_image_event = Clock.schedule_interval(self.load_image, 1/24)
        else:
            self.load_image_event.cancel()
            self.root.ids.camera.reload()

    def build(self):
        return Builder.load_string(UI)
    
    def on_start(self):
        if(DEBUG):
            self.fps_monitor_start()
        # self.root.ids.camera.texture = self.black_texture

if(__name__ == "__main__"):
    App().run()
