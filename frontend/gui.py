from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.graphics.texture import Texture
from kivy.clock import Clock
from kivy.network.urlrequest import UrlRequest

from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton
from kivymd.uix.transition.transition import MDSlideTransition
from kivymd.uix.snackbar import MDSnackbar
from kivymd.uix.label import MDLabel

import cv2
from camera import Camera
from hand_detector import HandDetector
from sign_detector import SignDetector
import threading
from functools import partial
import json
import re
import os

import pyautogui as pag
import pygetwindow as pgw
import pywinauto as pwa

from utils import Utils

from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

DEBUG = True
DOMAIN = "http://127.0.0.1:8000/"

Window.fullscreen = "auto"
Window.title = "Touchless"

UI = """

MDScreenManager:

    # MDScreen:
        
    #     MDLabel:
    #         text : "Signing you in..."
    #         halign : "center"
    #         font_size : "20sp"
    #         bold : True

    #     MDProgressBar:
    #         id: signing_you_in_progress
    #         color : app.theme_color_dark
    #         size_hint : (0.7, None)
    #         type: "determinate"
    #         running_duration: 0.5
    #         catching_duration: 1
    #         pos_hint : {"center_x" : 0.5, "center_y" : 0.45}

    # MDScreen:

    #     name : "sign_in"

    #     MDBoxLayout:

    #         orientation : "vertical"
    #         spacing : "0dp"
    #         # md_bg_color : app.theme_color_light

    #         MDTopAppBar:

    #             id : home_screen_top_app_bar
    #             title : "Sign in"
    #             anchor_title : "left"
    #             # left_action_items : [["menu", lambda x : app.temp()]]
    #             md_bg_color : app.theme_color_dark
    #             elevation : 0
            
    #         MDCard:
    #             # md_bg_color : [1, 0, 0, 1]
    #             size_hint : (0.35, 1)
    #             pos_hint : {"center_x" : 0.5, "center_y" : 0.5}

    #             MDBoxLayout:

    #                 orientation : "vertical"
    #                 spacing : "20dp"
    #                 padding : "20dp"
    #                 # md_bg_color : [0, 0, 1, 1]

    #                 MDProgressBar:
    #                     id: sign_in_progress
    #                     color : app.theme_color_dark
    #                     size_hint_y : None
    #                     type: "determinate"
    #                     running_duration: 0.5
    #                     catching_duration: 1

    #                 MDTextField:

    #                     id : sign_in_username
    #                     hint_text: "Username"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"

    #                     icon_right: "account"
    #                     icon_right_color_focus: app.theme_color_dark

    #                 MDTextField:

    #                     id : sign_in_password
    #                     hint_text: "Enter your password"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"
    #                     password : True

    #                     icon_right: "lock"
    #                     icon_right_color_focus: app.theme_color_dark

    #                 MDBoxLayout:

    #                     orientation : "horizontal"
    #                     spacing : "0dp"
    #                     padding : "0dp"
    #                     size_hint : (1, 0.05)
    #                     # md_bg_color : [1, 1, 0, 1]

    #                     MDCheckbox:
    #                         id : sign_in_show_password_checkbox
    #                         size_hint: None, None
    #                         size: "48dp", "48dp"
    #                         pos_hint: {'center_x': .1, 'center_y': .8}
    #                         on_release : app.show_hide_sign_in_password()
    #                         color_active : app.theme_color_dark

    #                     MDLabel:
    #                         text : "Show Password"
    #                         pos_hint : {'center_x': .5, 'center_y': .8}

                        
    #                     MDTextButton:
    #                         text : "Forgot Password?"
    #                         pos_hint : {'center_x': .5, 'center_y': .8}
    #                         on_release : app.redirect_to_reset_password_page()
    #                         color : app.theme_color_dark

    #                 MDWidget:
    #                     # md_bg_color : [1, 0, 1, 1]
    #                     size_hint : (1, 0.001)

    #                 MDRaisedButton:

    #                     id : sign_in
    #                     text : "Sign in"
    #                     font_size : "18sp"
    #                     pos_hint : {'center_x' : 0.5, 'center_y' : 0.5}
    #                     on_release : app.sign_in()
    #                     md_bg_color : app.theme_color_dark

    #                     # md_bg_color_disabled : app.theme_color_dark
    #                     # disabled_color : [1, 1, 1, 0]

    #                     elevation : 0
    #                     shadow_softness : 80
    #                     shadow_softness_size : 2

    #                 MDWidget:
    #                     md_bg_color : app.theme_color_light
    #                     size_hint : (1, 0.002)

    #                 MDBoxLayout:
    #                     orientation : "vertical"
    #                     spacing : "10dp"
    #                     padding : "0dp"
    #                     size_hint : (1, 0.1)
    #                     # md_bg_color : [1, 0, 0, 1]

    #                     MDLabel:
    #                         text : "Don't have an account?"

    #                     MDTextButton:
    #                         text : "Sign up"
    #                         on_release : app.redirect_to_sign_up_page()
    #                         color : app.theme_color_dark
                    

    #                 MDWidget:
    #                     # md_bg_color : [1, 0, 0, 1]
    #                     size_hint : (1, 0.7)

    #         # MDWidget:

    # MDScreen:

    #     name : "password_reset"

    #     MDBoxLayout:

    #         orientation : "vertical"
    #         spacing : "0dp"
    #         # md_bg_color : [1, 0, 0, 1]

    #         MDTopAppBar:

    #             id : home_screen_top_app_bar
    #             title : "Reset Password"
    #             anchor_title : "left"
    #             left_action_items : [["arrow-left", lambda x : app.redirect_to_sign_in_page()]]
    #             md_bg_color : app.theme_color_dark
    #             elevation : 0
            
    #         MDCard:
    #             # md_bg_color : [1, 0, 0, 1]
    #             size_hint : (0.35, 1)
    #             pos_hint : {"center_x" : 0.5, "center_y" : 0.5}

    #             MDBoxLayout:

    #                 orientation : "vertical"
    #                 spacing : "20dp"
    #                 padding : "20dp"
    #                 # md_bg_color : [0, 1, 0, 1]

    #                 MDProgressBar:
    #                     id: password_reset_progress
    #                     color : app.theme_color_dark
    #                     size_hint_y : None
    #                     type: "determinate"
    #                     running_duration: 0.5
    #                     catching_duration: 1

    #                 MDTextField:

    #                     id : reset_password_username
    #                     hint_text: "Username"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"

    #                     icon_right: "account"
    #                     icon_right_color_focus: app.theme_color_dark

    #                 MDBoxLayout:
    #                     orientation : "horizontal"
    #                     spacing : "10dp"
    #                     padding : "0dp"
    #                     size_hint : (1, 0.05)
    #                     # md_bg_color : [1, 1, 0, 1]

    #                     MDTextField:

    #                         id : reset_password_email
    #                         hint_text: "Enter your email"
    #                         mode: "rectangle"
    #                         line_color_focus : app.theme_color_dark
    #                         hint_text_color_focus : app.theme_color_dark
    #                         text_color_focus: "black"
    #                         pos_hint : {'center_x' : 0.5, 'center_y' : 0.5}

    #                         icon_right: "email"
    #                         icon_right_color_focus: app.theme_color_dark

    #                     MDRaisedButton:

    #                         id : reset_password_send_otp
    #                         text : "Send OTP"
    #                         font_size : "18sp"
    #                         pos_hint : {'center_x' : 0.5, 'center_y' : 0.45}
    #                         on_release : app.reset_password_send_otp()
    #                         md_bg_color : app.theme_color_dark

    #                         # md_bg_color_disabled : app.theme_color_dark
    #                         # disabled_color : [1, 1, 1, 0]
                        
    #                         elevation : 0
    #                         shadow_softness : 80
    #                         shadow_softness_size : 2


    #                 MDTextField:

    #                     id : reset_password_otp
    #                     hint_text: "Enter OTP"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"

    #                 MDTextField:

    #                     id : reset_password_password
    #                     hint_text: "Enter your password"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"
    #                     password : True

    #                     icon_right: "lock"
    #                     icon_right_color_focus: app.theme_color_dark

    #                 MDTextField:

    #                     id : reset_password_confirm_password
    #                     hint_text: "Confirm your password"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"
    #                     password : True

    #                     icon_right: "lock"
    #                     icon_right_color_focus: app.theme_color_dark

    #                 MDBoxLayout:

    #                     orientation : "horizontal"
    #                     spacing : "0dp"
    #                     padding : "0dp"
    #                     size_hint : (1, 0.01)
    #                     # md_bg_color : [1, 1, 0, 1]

    #                     MDCheckbox:
    #                         id : reset_password_show_password_checkbox
    #                         size_hint: None, None
    #                         size: "48dp", "48dp"
    #                         pos_hint: {'center_x': .1, 'center_y': .8}
    #                         on_release : app.show_hide_reset_password_password()
    #                         color_active : app.theme_color_dark

    #                     MDLabel:
    #                         text : "Show Password"
    #                         pos_hint : {'center_x': .5, 'center_y': .8}

    #                 MDWidget:
    #                     # md_bg_color : [1, 0, 1, 1]
    #                     size_hint : (1, 0.001)

    #                 MDRaisedButton:

    #                     id : reset_password
    #                     text : "Reset Password"
    #                     font_size : "18sp"
    #                     pos_hint : {'center_x' : 0.5, 'center_y' : 0.5}
    #                     on_release : app.reset_password()
    #                     md_bg_color : app.theme_color_dark

    #                     # md_bg_color_disabled : app.theme_color_dark
    #                     # disabled_color : [1, 1, 1, 0]

    #                     elevation : 0
    #                     shadow_softness : 80
    #                     shadow_softness_size : 2

    #                     MDSpinner:
    #                         id : reset_password_spinner
    #                         color : [1, 1, 1, 1]
    #                         size_hint: None, None
    #                         size: dp(16), dp(16)
    #                         line_width : "1.5dp"
    #                         active: False
                            
    #                 MDWidget:
    #                     size_hint : (1, 0.15)
    #                     # md_bg_color : [1, 1, 0, 1]
    # MDScreen:

    #     name : "sign_up"

    #     MDBoxLayout:

    #         orientation : "vertical"
    #         spacing : "0dp"
    #         # md_bg_color : [1, 0, 0, 1]

    #         MDTopAppBar:

    #             id : home_screen_top_app_bar
    #             title : "Sign up"
    #             anchor_title : "left"
    #             left_action_items : [["arrow-left", lambda x : app.redirect_to_sign_in_page()]]
    #             right_action_items : [["dots-vertical", lambda x: app.temp()]]
    #             md_bg_color : app.theme_color_dark
    #             elevation : 0
            
    #         MDCard:
    #             # md_bg_color : [1, 0, 0, 1]
    #             size_hint : (0.35, 1)
    #             pos_hint : {"center_x" : 0.5, "center_y" : 0.5}

    #             MDBoxLayout:

    #                 orientation : "vertical"
    #                 spacing : "20dp"
    #                 padding : "20dp"
    #                 # md_bg_color : [0, 1, 0, 1]

    #                 MDProgressBar:
    #                     id: sign_up_progress
    #                     color : app.theme_color_dark
    #                     size_hint_y : None
    #                     type: "determinate"
    #                     running_duration: 0.5
    #                     catching_duration: 1

    #                 MDTextField:

    #                     id : sign_up_username
    #                     hint_text: "Username"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"

    #                     icon_right: "account"
    #                     icon_right_color_focus: app.theme_color_dark

    #                 MDTextField:

    #                     id : sign_up_password
    #                     hint_text: "Enter your password"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"
    #                     password : True

    #                     icon_right: "lock"
    #                     icon_right_color_focus: app.theme_color_dark

    #                 MDTextField:

    #                     id : sign_up_confirm_password
    #                     hint_text: "Confirm your password"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"
    #                     password : True

    #                     icon_right: "lock"
    #                     icon_right_color_focus: app.theme_color_dark

    #                 MDBoxLayout:

    #                     orientation : "horizontal"
    #                     spacing : "0dp"
    #                     padding : "0dp"
    #                     size_hint : (1, 0.2)
    #                     # md_bg_color : [0, 0, 1, 1]

    #                     MDCheckbox:
    #                         id : sign_up_show_password_checkbox
    #                         size_hint: None, None
    #                         size: "48dp", "48dp"
    #                         pos_hint: {'center_x': .1, 'center_y': .8}
    #                         on_release : app.show_hide_sign_up_password()
    #                         color_active : app.theme_color_dark

    #                     MDLabel:
    #                         text : "Show Password"
    #                         pos_hint : {'center_x': .5, 'center_y': .8}

    #                 MDBoxLayout:
    #                     orientation : "horizontal"
    #                     spacing : "10dp"
    #                     padding : "0dp"
    #                     size_hint : (1, 0.4)
    #                     # md_bg_color : [1, 1, 0, 1]

    #                     MDTextField:

    #                         id : sign_up_email
    #                         hint_text: "Enter your email"
    #                         mode: "rectangle"
    #                         line_color_focus : app.theme_color_dark
    #                         hint_text_color_focus : app.theme_color_dark
    #                         text_color_focus: "black"
    #                         pos_hint : {'center_x' : 0.5, 'center_y' : 0.5}

    #                         icon_right: "email"
    #                         icon_right_color_focus: app.theme_color_dark

    #                     MDRaisedButton:

    #                         id : sign_up_send_otp
    #                         text : "Send OTP"
    #                         font_size : "18sp"
    #                         pos_hint : {'center_x' : 0.5, 'center_y' : 0.45}
    #                         on_release : app.sign_up_send_otp()
    #                         md_bg_color : app.theme_color_dark

    #                         # md_bg_color_disabled : app.theme_color_dark
    #                         # disabled_color : [1, 1, 1, 0]
                        
    #                         elevation : 0
    #                         shadow_softness : 80
    #                         shadow_softness_size : 2

    #                 MDTextField:

    #                     id : sign_up_otp
    #                     hint_text: "Enter OTP"
    #                     mode: "rectangle"
    #                     line_color_focus : app.theme_color_dark
    #                     hint_text_color_focus : app.theme_color_dark
    #                     text_color_focus: "black"

    #                 MDWidget:
    #                     # md_bg_color : [1, 0, 1, 1]
    #                     size_hint : (1, 0.01)

    #                 MDRaisedButton:

    #                     id : sign_up
    #                     text : "Sign up"
    #                     font_size : "18sp"
    #                     pos_hint : {'center_x' : 0.5, 'center_y' : 0.5}
    #                     on_release : app.sign_up()
    #                     md_bg_color : app.theme_color_dark

    #                     # md_bg_color_disabled : app.theme_color_dark
    #                     # disabled_color : [1, 1, 1, 0]

    #                     elevation : 0
    #                     shadow_softness : 80
    #                     shadow_softness_size : 2

                    
    #                 MDWidget:
    #                     md_bg_color : [1, 0, 1, 1]
    #                     size_hint : (1, 0.005)

    #                 MDBoxLayout:
    #                     orientation : "vertical"
    #                     spacing : "10dp"
    #                     padding : "0dp"
    #                     size_hint : (1, 0.3)
    #                     # md_bg_color : [0, 1, 1, 1]

    #                     MDLabel:
    #                         text : "Already have an account?"

    #                     MDTextButton:
    #                         text : "Sign in"
    #                         on_release : app.redirect_to_sign_in_page()
    #                         color : app.theme_color_dark
                
    #                 MDWidget:
    #                     # md_bg_color : [1, 0, 1, 1]
    #                     size_hint : (1, 0.5)
                
    #             # MDWidget:
    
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
                                                    # size_hint : (0.5, 1)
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
                                                        md_bg_color : app.rose

                                                        MDLabel:
                                                            id : category_label
                                                            text : "None"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                                
                                                # Category Lock
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "20dp"
                                                    # md_bg_color : [0.5, 0, 0.5, 1]

                                                    MDIcon:
                                                        id : category_lock_icon
                                                        icon : "lock-open"
                                                        font_size : "32dp"
                                                        pos_hint : {"center_x" : 0.5, "center_y" : 0.5}
                                                        color : app.dim_gray
                                            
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
                                                    # size_hint : (0.5, 1)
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
                                                        md_bg_color : app.rose

                                                        MDLabel:
                                                            id : count_label
                                                            text : "0"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                                
                                                # Count Lock
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "20dp"
                                                    # md_bg_color : [0.5, 0, 0.5, 1]

                                                    MDIcon:
                                                        id : count_lock_icon
                                                        icon : "lock-open"
                                                        font_size : "32dp"
                                                        pos_hint : {"center_x" : 0.5, "center_y" : 0.5}
                                                        color : app.dim_gray

                                            MDBoxLayout:
                                                orientation : "horizontal"
                                                spacing : "0dp"
                                                padding : "0dp"
                                                size_hint : (1, 0.5)
                                                # md_bg_color : [0, 0.5, 0.5, 1]


                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    # md_bg_color : [0, 1, 0, 1]

                                                    MDCard:
                                                        id : content_fetch_card
                                                        padding : "5dp"
                                                        md_bg_color : app.theme_color_dark
                                                        opacity : 0

                                                        MDRelativeLayout:

                                                            MDLabel:
                                                                text : "Fetching Content"
                                                                color : "white"
                                                                halign : "center"
                                                                pos_hint: {'center_x': 0.40, 'center_y': .5}
                                                                bold : True
                        
                                                        
                                                            MDSpinner:
                                                                id : content_fetch_spinner
                                                                active : False
                                                                size_hint: None, None
                                                                size: dp(28), dp(28)
                                                                pos_hint: {'center_x': 0.65, 'center_y': .5}
                                                                color : "white"
                                                                line_width : 3

                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    size_hint : (0.5, 1)
                                                    # md_bg_color : [0, 0, 1, 1]
                                            
                                            MDBoxLayout:
                                                # md_bg_color : [1, 0, 0, 1]
                                                size_hint : (1, 0.5)


                                    # Right Panel
                                    MDBoxLayout:
                                        orientation : "vertical"
                                        spacing : "0dp"
                                        padding : "0dp"
                                        # md_bg_color : app.theme_color_light

                                        MDCard:
                                            padding : "5dp"
                                            # md_bg_color : [1, 0, 0, 1] 
                                            md_bg_color : app.theme_color_light

                                            AnchorLayout:
                                                anchor_x : "left"
                                                anchor_y : "top"
                                                padding : "5dp"

                                                MDLabel:
                                                    id : content_label
                                                    text : ""
                                                    size_hint_y : None
                                                    height : self.texture_size[1]
                                                    bold : True
                                                
                            MDBottomNavigationItem:
                                id : gesture
                                name: "gesture"
                                text: "Gesture"
                                icon: "gesture"
                                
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
                                                id : gesture_camera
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
                                                        id : gesture_camera_switch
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

                                                        on_active : app.gesture_camera_switch()
                                            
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
                                                    # size_hint : (0.5, 1)
                                                    # md_bg_color : [1, 0, 1, 1]

                                                    MDCard:
                                                        padding : "5dp"
                                                        md_bg_color : app.theme_color_dark

                                                        MDLabel:
                                                            text : "Action"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                                
                                                # Current Action
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    # md_bg_color : [0.5, 0, 0.5, 1]

                                                    MDCard:
                                                        padding : "5dp"
                                                        md_bg_color : app.rose

                                                        MDLabel:
                                                            id : action_label
                                                            text : "None"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                                
                                                # Action Lock
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "35dp"
                                                    # md_bg_color : [0.5, 0, 0.5, 1]

                                                    MDIcon:
                                                        id : action_lock_icon
                                                        icon : "lock-open"
                                                        font_size : "32dp"
                                                        pos_hint : {"center_x" : 0.5, "center_y" : 0.5}
                                                        color : app.dim_gray
                                            
                                            # Sub-action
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
                                                    # size_hint : (0.5, 1)
                                                    # md_bg_color : [1, 0, 0, 1]

                                                    MDCard:
                                                        padding : "5dp"
                                                        md_bg_color : app.theme_color_dark

                                                        MDLabel:
                                                            text : "Sub Action"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                                
                                                # Current Sub Action
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    # md_bg_color : [0, 1, 0, 1]

                                                    MDCard:
                                                        padding : "5dp"
                                                        md_bg_color : app.rose

                                                        MDLabel:
                                                            id : sub_action_label
                                                            text : "None"
                                                            color : "white"
                                                            halign : "center"
                                                            bold : True
                                                
                                                # Sub Action Lock
                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "35dp"
                                                    # md_bg_color : [0.5, 0, 0.5, 1]

                                                    MDIcon:
                                                        id : sub_action_lock_icon
                                                        icon : "lock-open"
                                                        font_size : "32dp"
                                                        pos_hint : {"center_x" : 0.5, "center_y" : 0.5}
                                                        color : app.dim_gray

                                            MDBoxLayout:
                                                orientation : "horizontal"
                                                spacing : "0dp"
                                                padding : "0dp"
                                                size_hint : (1, 0.5)
                                                # md_bg_color : [0, 0.5, 0.5, 1]


                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    # md_bg_color : [0, 1, 0, 1]

                                                    MDCard:
                                                        id : content_fetch_card
                                                        padding : "5dp"
                                                        md_bg_color : app.theme_color_dark
                                                        opacity : 0

                                                        MDRelativeLayout:

                                                            MDLabel:
                                                                text : "Fetching Content"
                                                                color : "white"
                                                                halign : "center"
                                                                pos_hint: {'center_x': 0.40, 'center_y': .5}
                                                                bold : True
                        
                                                        
                                                            MDSpinner:
                                                                id : content_fetch_spinner
                                                                active : False
                                                                size_hint: None, None
                                                                size: dp(28), dp(28)
                                                                pos_hint: {'center_x': 0.65, 'center_y': .5}
                                                                color : "white"
                                                                line_width : 3

                                                MDBoxLayout:
                                                    oriendtaion : "vertical"
                                                    spacing : "0dp"
                                                    padding : "5dp"
                                                    size_hint : (0.5, 1)
                                                    # md_bg_color : [0, 0, 1, 1]
                                            
                                            MDBoxLayout:
                                                # md_bg_color : [1, 0, 0, 1]
                                                size_hint : (1, 0.5)


                                    # Right Panel
                                    MDBoxLayout:
                                        orientation : "vertical"
                                        spacing : "0dp"
                                        padding : "0dp"
                                        # md_bg_color : app.theme_color_light

                                        MDCard:
                                            padding : "5dp"
                                            # md_bg_color : [1, 0, 0, 1] 
                                            md_bg_color : app.theme_color_light

                                            AnchorLayout:
                                                anchor_x : "left"
                                                anchor_y : "top"
                                                padding : "5dp"

                                                MDLabel:
                                                    id : gesture_label
                                                    text : ""
                                                    size_hint_y : None
                                                    height : self.texture_size[1]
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
                        on_release : app.logout()
    
        
"""

class App(MDApp):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.domain = DOMAIN
        
        self.theme_color_dark = "#512da8"
        self.theme_color_light = "#D1C4E9"
        self.rose = "#ff0080"
        self.rose_light = "#F6D5E6"
        self.dim_gray = "#696969"
        # self.theme_font = FONT

        self.frame_rate = 48
        self.frame_width = 1280
        self.frame_height = 800
        self.cam = Camera(width = self.frame_width, height = self.frame_height)
        
        self.detector = HandDetector(max_num_hands = 2, frame_width = self.frame_width, frame_height = self.frame_height)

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
            "news_count" : 0,
            "category_lock" : False,
            "news_count_lock" : False,
            "master_lock" : False,
            "thread_lock" : False,
        }


        self.right_hand_gesture_map = {
            1 : "Minimize",
            2 : "Restore",
            3 : "Maximize",
            4 : "Close",
            5 : "Task Switch",
        }

        self.left_hand_gesture_map = {
            1 : "Cursor",
            2 : "Volume",
            3 : "Play/Pause",
        }

        self.gesture_control_dict = {
            "current_gesture" : None,
            "current_gesture_lock" : False,
            "left_click_lock" : False,
            "right_click_lock" : False,
        }

        screen_width, screen_height = pag.size()
        self.scaling_factor_x = screen_width / self.frame_width
        self.scaling_factor_y = screen_height / self.frame_height
        
        print(self.scaling_factor_x, self.scaling_factor_y)

        try:
            _ = self.cam.get_frame()
            print("[INFO] Camera pre-initialized")
        except Exception as e:
            print(f"[WARNING] Camera pre-init failed: {e}")

        self.session_id = ""
        self.csrf_token = ""


        session_file_path = "session.json"
        if(not os.path.exists(session_file_path)):
            with open(session_file_path, "w") as f:
                json.dump({"session_id" : self.session_id, "csrf_token" : self.csrf_token}, f)
        
        else:
            with open(session_file_path, "r") as f:
                session_data = json.load(f)
                self.session_id = session_data.get("session_id", "")
                self.csrf_token = session_data.get("csrf_token", "")
        

        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(
            IAudioEndpointVolume._iid_, CLSCTX_ALL, None
        )
        self.volume = cast(interface, POINTER(IAudioEndpointVolume))
    
    def signing_you_in(self):
        self.root.ids.signing_you_in_progress.start()

        def on_success(request, result):

            self.root.ids.signing_you_in_progress.stop()

            if(result["is_logged_in"]):
                self.root.transition = MDSlideTransition()
                self.root.transition.direction = "up"
                self.root.current = "home"
            
            else:
                self.root.transition = MDSlideTransition()
                self.root.transition.direction = "left"
                self.root.current = "sign_in"
        
        def on_failure(request, result):
            self.root.ids.signing_you_in_progress.stop()

            self.root.transition = MDSlideTransition()
            self.root.transition.direction = "left"
            self.root.current = "sign_in"
        
        url = self.domain + "api/is_logged_in/"
        headers = {
            'Content-type': 'application/json',
            'Accept': 'application/json',
            'Cookie' : f'sessionid={self.session_id}; csrftoken={self.csrf_token}',
            'X-CSRFToken': self.csrf_token
        }

        UrlRequest(
            url,
            req_headers = headers,
            on_success = on_success,
            on_failure = on_failure,
            method = "POST"
        )
    
    def show_hide_sign_in_password(self):

        if self.root.ids.sign_in_show_password_checkbox.active:
            self.root.ids.sign_in_password.password = False
        else:
            self.root.ids.sign_in_password.password = True

    def redirect_to_reset_password_page(self):

        self.root.transition = MDSlideTransition()
        self.root.transition.direction = "left"
        self.root.current = "password_reset"
    
    
    def redirect_to_sign_up_page(self):
        self.root.transition = MDSlideTransition()
        self.root.transition.direction = "left"
        self.root.current = "sign_up"
    
    def check_password_strength(self, password):
        # Check length
        if len(password) < 8:
            return False, "Password must be at least 8 characters."

        # Check for uppercase letters
        if not re.search(r'[A-Z]', password):
            return False, "Password needs an uppercase letter."

        # Check for lowercase letters
        if not re.search(r'[a-z]', password):
            return False, "Password needs a lowercase letter."

        # Check for digits
        if not re.search(r'[0-9]', password):
            return False, "Password needs a digit."

        # Check for special characters
        if not re.search(r'[\W_]', password):
            return False, "Password needs a special character."

        return True, "Password is strong."
    
    def reset_password_send_otp(self):
        if (self.root.ids.reset_password_username.text == ""):
            MDSnackbar(
                MDLabel(text="Username is required."),
                duration=1.5
            ).open()
            return

        if (self.root.ids.reset_password_email.text == ""):
            MDSnackbar(
                MDLabel(text="Email is required."),
                duration=1.5
            ).open()
            return

        def on_success(request, result):
            MDSnackbar(
                MDLabel(text="OTP sent successfully."),
                duration=1.5
            ).open()

            self.root.ids.reset_password_send_otp.disabled = False
            self.root.ids.password_reset_progress.color = "white"
            self.root.ids.password_reset_progress.stop()

        def on_failure(request, result : dict):
            MDSnackbar(
                MDLabel(text = list(result.values())[0]),
                duration=1.5
            ).open()
            

            self.root.ids.reset_password_send_otp.disabled = False
            self.root.ids.password_reset_progress.color = "white"
            self.root.ids.password_reset_progress.stop()

        url = self.domain + "api/generate_reset_password_otp/"
        headers = {
            'Content-type': 'application/json',
            'Accept': 'application/json'
        }
        body = json.dumps(
            {
                "username" : self.root.ids.reset_password_username.text,
                "email" : self.root.ids.reset_password_email.text
            }
        )

        UrlRequest(
            url,
            on_success = on_success,
            req_headers = headers,
            req_body = body, 
            on_failure = on_failure
        )

        self.root.ids.reset_password_send_otp.disabled = True
        self.root.ids.password_reset_progress.color = self.theme_color_dark
        self.root.ids.password_reset_progress.start()
    
    def show_hide_reset_password_password(self):
        if (self.root.ids.reset_password_show_password_checkbox.active):
            self.root.ids.reset_password_password.password = False
            self.root.ids.reset_password_confirm_password.password = False
        else:
            self.root.ids.reset_password_password.password = True
            self.root.ids.reset_password_confirm_password.password = True
    
    def reset_password(self):
        if (self.root.ids.reset_password_username.text == ""):
            MDSnackbar(
                MDLabel(text="Username is required."),
                duration=1.5
            ).open()
            return

        if (self.root.ids.reset_password_email.text == ""):
            MDSnackbar(
                MDLabel(text="Email is required."),
                duration=1.5
            ).open()
            return


        if (self.root.ids.reset_password_otp.text == ""):
            MDSnackbar(
                MDLabel(text="OTP is required."),
                duration=1.5
            ).open()
            return

        if (self.root.ids.reset_password_password.text == ""):
            MDSnackbar(
                MDLabel(text="Password is required."),
                duration=1.5
            ).open()
            return

        if (self.root.ids.reset_password_password.text != self.root.ids.reset_password_confirm_password.text):
            MDSnackbar(
                MDLabel(text="Passwords do not match."),
                duration=1.5
            ).open()
            return

        is_strong, message = self.check_password_strength(
            self.root.ids.reset_password_password.text)

        if (not is_strong):
            MDSnackbar(
                MDLabel(text=message),
                duration=1.5
            ).open()
            return
        
        def on_success(request, result):
            MDSnackbar(
                MDLabel(text = list(result.values())[0]),
                duration=1.5
            ).open()

            self.root.ids.reset_password.disabled = False
            self.root.ids.password_reset_progress.color = "white"
            self.root.ids.password_reset_progress.stop()

            self.root.ids.reset_password_username.text = ""
            self.root.ids.reset_password_email.text = ""
            self.root.ids.reset_password_otp.text = ""
            self.root.ids.reset_password_password.text = ""
            self.root.ids.reset_password_confirm_password.text = ""
            self.root.transition = MDSlideTransition()
            self.root.transition.direction = "right"
            self.root.current = "sign_in"
        
        def on_failure(request, result : dict):
            MDSnackbar(
                MDLabel(text = list(result.values())[0]),
                duration=1.5
            ).open()
            
            self.root.ids.reset_password.disabled = False
            self.root.ids.password_reset_progress.color = "white"
            self.root.ids.password_reset_progress.stop()
        
        url = self.domain + "api/reset_password/"
        headers = {
            'Content-type': 'application/json',
            'Accept': 'application/json'
        }
        body = json.dumps(
            {
                "username" : self.root.ids.reset_password_username.text,
                "email" : self.root.ids.reset_password_email.text,
                "otp" : self.root.ids.reset_password_otp.text,
                "new_password" : self.root.ids.reset_password_password.text
            }
        )

        UrlRequest(
            url,
            on_success = on_success,
            req_headers = headers,
            req_body = body, 
            on_failure = on_failure
        )

        self.root.ids.reset_password.disabled = True
        self.root.ids.password_reset_progress.color = self.theme_color_dark
        self.root.ids.password_reset_progress.start()
    
    def show_hide_sign_up_password(self):

        if (self.root.ids.sign_up_show_password_checkbox.active):
            self.root.ids.sign_up_password.password = False
            self.root.ids.sign_up_confirm_password.password = False
        else:
            self.root.ids.sign_up_password.password = True
            self.root.ids.sign_up_confirm_password.password = True
    
    def sign_up_send_otp(self):

        if (self.root.ids.sign_up_email.text == ""):
            MDSnackbar(
                MDLabel(text="Email is required."),
                duration=1.5
            ).open()
            return

        def on_success(request, result):
            MDSnackbar(
                MDLabel(text="OTP sent successfully."),
                duration=1.5
            ).open()

            self.root.ids.sign_up_send_otp.disabled = False
            self.root.ids.sign_up_progress.color = "white"
            self.root.ids.sign_up_progress.stop()
            
        
        def on_failure(request, result : dict):
            
            MDSnackbar(
                MDLabel(text = list(result.values())[0][0]),
                duration=1.5
            ).open()
            
            self.root.ids.sign_up_send_otp.disabled = False
            self.root.ids.sign_up_progress.color = "white"
            self.root.ids.sign_up_progress.stop()
            

        url = self.domain + "api/generate_registration_otp/"
        headers = {
            'Content-type': 'application/json',
            'Accept': 'application/json'
        }
        body = json.dumps(
            {
                "email" : self.root.ids.sign_up_email.text
            }
        )

        UrlRequest(
            url,
            on_success = on_success,
            req_headers = headers,
            req_body = body, 
            on_failure = on_failure
        )

        self.root.ids.sign_up_send_otp.disabled = True
        self.root.ids.sign_up_progress.color = self.theme_color_dark
        self.root.ids.sign_up_progress.start()
        
    
    def sign_up(self):

        if (self.root.ids.sign_up_username.text == ""):
            MDSnackbar(
                MDLabel(text="Username is required."),
                duration=1.5
            ).open()
            return

        if (self.root.ids.sign_up_password.text == ""):
            MDSnackbar(
                MDLabel(text="Password is required."),
                duration=1.5
            ).open()
            return

        if (self.root.ids.sign_up_password.text != self.root.ids.sign_up_confirm_password.text):
            MDSnackbar(
                MDLabel(text="Passwords do not match."),
                duration=1.5
            ).open()
            return

        is_strong, message = self.check_password_strength(
            self.root.ids.sign_up_password.text)

        if (not is_strong):
            MDSnackbar(
                MDLabel(text=message),
                duration=1.5
            ).open()
            return

        if (self.root.ids.sign_up_email.text == ""):
            MDSnackbar(
                MDLabel(text="Email is required."),
                duration=1.5
            ).open()
            return

        if (self.root.ids.sign_up_otp.text == ""):
            MDSnackbar(
                text="OTP is required.",
                duration=1.5
            ).open()
            return
        
        def on_success(request, result):
            MDSnackbar(
                MDLabel(text = list(result.values())[0]),
                duration=1.5
            ).open()

            self.root.ids.sign_up.disabled = False
            self.root.ids.sign_up_progress.color = "white"
            self.root.ids.sign_up_progress.stop()
            
            self.root.ids.sign_up_username.text = ""
            self.root.ids.sign_up_password.text = ""
            self.root.ids.sign_up_confirm_password.text = ""             
            self.root.ids.sign_up_email.text = ""
            self.root.ids.sign_up_otp.text = ""

            self.root.transition = MDSlideTransition()
            self.root.transition.direction = "right"
            self.root.current = "sign_in"
        
        def on_failure(request, result : dict):
            MDSnackbar(
                MDLabel(text = list(result.values())[0]),
                duration=1.5
            ).open()
            
            self.root.ids.sign_up.disabled = False
            self.root.ids.sign_up_progress.color = "white"
            self.root.ids.sign_up_progress.stop()
            

        url = self.domain + "api/registration/"
        headers = {
            'Content-type': 'application/json',
            'Accept': 'application/json'
        }
        
        body = json.dumps(
            {
                "username" : self.root.ids.sign_up_username.text,
                "password" : self.root.ids.sign_up_password.text,                
                "email" : self.root.ids.sign_up_email.text,
                "otp" : self.root.ids.sign_up_otp.text
            }
        )

        UrlRequest(
            url,
            on_success = on_success,
            req_headers = headers,
            req_body = body, 
            on_failure = on_failure
        )

        self.root.ids.sign_up.disabled = True
        self.root.ids.sign_up_progress.color = self.theme_color_dark
        self.root.ids.sign_up_progress.start()
    
    def redirect_to_sign_in_page(self):

        self.root.transition = MDSlideTransition()
        self.root.transition.direction = "right"
        self.root.current = "sign_in"
    
    def sign_in(self):
        if (self.root.ids.sign_in_username.text == ""):
            MDSnackbar(
                MDLabel(text="Username is required."),
                duration=1.5
            ).open()
            return

        if (self.root.ids.sign_in_password.text == ""):
            MDSnackbar(
                MDLabel(text="Password is required."),
                duration=1.5
            ).open()
            return

        def on_success(request, result):

            headers = request.resp_headers
            cookies = headers.get('Set-Cookie', '')
            for part in cookies.split(';'):
                if('sessionid=' in part):
                    sessionid = part.split('sessionid=')[1]
                if('csrftoken=' in part):
                    csrftoken = part.split('csrftoken=')[1]

            self.session_id = sessionid
            self.csrf_token = csrftoken

            with open("session.json", "w") as f:
                json.dump({"session_id" : self.session_id, "csrf_token" : self.csrf_token}, f)

            self.root.transition = MDSlideTransition()
            self.root.transition.direction = "right"
            self.root.current = "home"
            
            MDSnackbar(
                MDLabel(text = list(result.values())[0]),
                duration=1.5
            ).open()

            self.root.ids.sign_in.disabled = False
            self.root.ids.sign_in_progress.color = "white"
            self.root.ids.sign_in_progress.stop()
            
        
        def on_failure(request, result : dict):
            MDSnackbar(
                MDLabel(text = list(result.values())[0]),
                duration=1.5
            ).open()
            
            self.root.ids.sign_in.disabled = False
            self.root.ids.sign_in_progress.color = "white"
            self.root.ids.sign_in_progress.stop()
            

        url = self.domain + "api/login/"
        headers = {
            'Content-type': 'application/json',
            'Accept': 'application/json'
        }
        
        body = json.dumps(
            {
                "username" : self.root.ids.sign_in_username.text,
                "password" : self.root.ids.sign_in_password.text,                
            }
        )

        UrlRequest(
            url,
            on_success = on_success,
            req_headers = headers,
            req_body = body, 
            on_failure = on_failure
        )

        self.root.ids.sign_in.disabled = True
        self.root.ids.sign_in_progress.color = self.theme_color_dark
        self.root.ids.sign_in_progress.start()
    
    def logout(self):
        
        def on_success(request, result):
            self.session_id = ""
            self.csrf_token = ""

            with open("session.json", "w") as f:
                json.dump({"session_id" : self.session_id, "csrf_token" : self.csrf_token}, f)


            self.root.transition = MDSlideTransition()
            self.root.transition.direction = "left"
            self.root.current = "sign_in"
            
            MDSnackbar(
                MDLabel(text = list(result.values())[0]),
                duration=1.5
            ).open()
        
        def on_failure(request, result : dict):
            MDSnackbar(
                MDLabel(text = list(result.values())[0]),
                duration=1.5
            ).open()

        url = self.domain + "api/logout/"
        headers = {
            'Content-type': 'application/json',
            'Accept': 'application/json',
            'Cookie' : f'sessionid={self.session_id}; csrftoken={self.csrf_token}',
            'X-CSRFToken': self.csrf_token
        }
        
        UrlRequest(
            url,
            req_headers = headers,
            on_success = on_success,
            on_failure = on_failure,
            method = "POST"
        )


    def print_line(self, n):
        for _ in range(n):
            print("-", end = "")
        print()

    def display_text(self, frame, text, org, font = cv2.FONT_HERSHEY_DUPLEX, font_scale = 1, color = (0, 0, 255), thickness = 2):
        cv2.putText(frame, text, org, font, font_scale, color, thickness, cv2.LINE_AA)        

    def fetch_news(self, category, count):
        
        url = self.domain + "api/fetch_news/"
        headers = {
            'Content-type': 'application/json',
            'Accept': 'application/json',
            'Cookie' : f'sessionid={self.session_id}; csrftoken={self.csrf_token}',
            'X-CSRFToken': self.csrf_token
        }

        body = json.dumps(
            {
                "category" : category,
                "news_count" : count
            }
        )

        def on_success(request, result):

            self.control_dict["master_lock"] = False
            self.control_dict["category_lock"] = False 
            self.control_dict["news_count_lock"] = False

            self.root.ids.content_fetch_spinner.active = False
            self.root.ids.content_fetch_card.opacity = 0
            self.root.ids.content_label.text = result["news"]

        def on_failure(request, result):
            self.root.ids.content_fetch_spinner.active = False
            self.root.ids.content_fetch_card.opacity = 0
            
            def dismiss(btn):
                self.control_dict["master_lock"] = False
                self.control_dict["category_lock"] = False 
                self.control_dict["news_count_lock"] = False
                dialog.dismiss()
            
            dialog = MDDialog(
                    title = "Something went wrong!",
                    text = "Please check your internet connection and try again.",
                    buttons=[
                        MDFlatButton(
                            text="CANCEL",
                            theme_text_color = "Custom",
                            text_color = "white",
                            md_bg_color = self.theme_color_dark,
                            on_release = dismiss
                        ),
                    ],
                    auto_dismiss = False,
                )
            
            dialog.open()

        UrlRequest(
            url,
            req_headers = headers,
            req_body = body,
            on_success = on_success,
            on_failure = on_failure
        )


    def load_image(self, dt):
        
        frame = self.cam.get_frame()

        frame = self.detector.detect_hands(frame)
        landmarks_dict = self.detector.get_landmark_dict()

        if(SignDetector.detect_left_one(landmarks_dict)):
            # self.display_text(frame, text="LEFT 1", org = (50, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["category_lock"]):
                self.control_dict["category"] = f"1. {self.left_hand_map[1]}"
            
        elif(SignDetector.detect_left_two(landmarks_dict)):
            # self.display_text(frame, text="LEFT 2", org = (50, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["category_lock"]):
                self.control_dict["category"] = f"2. {self.left_hand_map[2]}"
        
        elif(SignDetector.detect_left_three(landmarks_dict)):
            # self.display_text(frame, text="LEFT 3", org = (50, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["category_lock"]):
                self.control_dict["category"] = f"3. {self.left_hand_map[3]}"
        
        elif(SignDetector.detect_left_four(landmarks_dict)):
            # self.display_text(frame, text="LEFT 4", org = (50, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["category_lock"]):
                self.control_dict["category"] = f"4. {self.left_hand_map[4]}"
        
        elif(SignDetector.detect_left_five(landmarks_dict)):
            # self.display_text(frame, text="LEFT 5", org = (50, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["category_lock"]):
                self.control_dict["category"] = f"5. {self.left_hand_map[5]}"
        
        elif(SignDetector.detect_left_thumbs_up(landmarks_dict)):
            # self.display_text(frame, text="LEFT THUMBS UP", org = (50, 50))
            if(not self.control_dict["master_lock"] and self.control_dict["category"]):
                self.control_dict["category_lock"] = True
        
        elif(SignDetector.detect_left_thumbs_down(landmarks_dict)):
            # self.display_text(frame, text="LEFT THUMBS DOWN", org = (50, 50))
            if(not self.control_dict["master_lock"]):
                self.control_dict["category_lock"] = False

        ####################################################################################################################################
        if(SignDetector.detect_right_one(landmarks_dict)):
            # self.display_text(frame, text="RIGHT 1", org = (self.frame_width - 350, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[1]
        
        elif(SignDetector.detect_right_two(landmarks_dict)):
            # self.display_text(frame, text="RIGHT 2", org = (self.frame_width - 350, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[2]
        
        elif(SignDetector.detect_right_three(landmarks_dict)):
            # self.display_text(frame, text="RIGHT 3", org = (self.frame_width - 350, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[3]
        
        elif(SignDetector.detect_right_four(landmarks_dict)):
            # self.display_text(frame, text="RIGHT 4", org = (self.frame_width - 350, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[4]
        
        elif(SignDetector.detect_right_five(landmarks_dict)):
            # self.display_text(frame, text="RIGHT 5", org = (self.frame_width - 350, 50))
            if(not self.control_dict["master_lock"] and not self.control_dict["news_count_lock"]):
                self.control_dict["news_count"] = self.right_hand_map[5]
        
        elif(SignDetector.detect_right_thumbs_up(landmarks_dict)):
            # self.display_text(frame, text="RIGHT THUMBS UP", org = (self.frame_width - 350, 50))
            if(not self.control_dict["master_lock"] and self.control_dict["news_count"]):
                self.control_dict["news_count_lock"] = True
        
        elif(SignDetector.detect_right_thumbs_down(landmarks_dict)):
            # self.display_text(frame, text="RIGHT THUMBS DOWN", org = (self.frame_width - 350, 50))
            if(not self.control_dict["master_lock"]):
                self.control_dict["news_count_lock"] = False

        ####################################################################################################################################
        
        # self.display_text(frame, text = f"Category : {self.control_dict["category"]}", org = (50, 100))
        self.root.ids.category_label.text = str(self.control_dict['category'])

        if(not self.control_dict["master_lock"]):
            
            if(self.control_dict["category_lock"]):
                # self.display_text(frame, text = f"Locked", org = (50, 150))
                self.root.ids.category_lock_icon.icon = "lock"
                self.root.ids.category_lock_icon.color = self.theme_color_dark
            else:
                self.root.ids.category_lock_icon.icon = "lock-open"
                self.root.ids.category_lock_icon.color = self.dim_gray


        # self.display_text(frame, text = f"Count : {self.control_dict["news_count"]}", org = (self.frame_width - 350, 100))
        self.root.ids.count_label.text = str(self.control_dict["news_count"])

        if(not self.control_dict["master_lock"]):
            if(not self.control_dict["master_lock"] and self.control_dict["news_count_lock"]):
                # self.display_text(frame, text = f"Locked", org = (self.frame_width - 350, 150))
                self.root.ids.count_lock_icon.icon = "lock"
                self.root.ids.count_lock_icon.color = self.theme_color_dark
                
            else:
                self.root.ids.count_lock_icon.icon = "lock-open"
                self.root.ids.count_lock_icon.color = self.dim_gray
            
        
        if(not self.control_dict["master_lock"] and self.control_dict["category_lock"] and self.control_dict["news_count_lock"]):
            
            self.control_dict["master_lock"] = True
            # self.display_text(frame, text="Fetching Content, Please Wait...", org = (self.frame_width//2 - 250, self.frame_height - 50))
            self.root.ids.content_fetch_spinner.active = True
            self.root.ids.content_fetch_card.opacity = 1
            
            self.control_dict["thread_lock"] = True
            self.fetch_news(self.control_dict["category"], self.control_dict["news_count"])
            
        buffer = cv2.flip(frame, 0).tostring()
        texture = Texture.create(size = (frame.shape[1], frame.shape[0]), colorfmt = "bgr")
        texture.blit_buffer(buffer, colorfmt = "bgr", bufferfmt = "ubyte")
        self.root.ids.camera.texture = texture
    
    def camera_switch(self):
        
        if(self.root.ids.camera_switch.active):
            self.load_image_event = Clock.schedule_interval(self.load_image, 1/self.frame_rate)

            if(self.root.ids.gesture_camera_switch.active):
                self.root.ids.gesture_camera_switch.active = False
        else:
            self.load_image_event.cancel()
            self.root.ids.camera.reload()

            self.control_dict["category"] = None
            self.root.ids.category_label.text = "None"
            
            self.control_dict["news_count"] = 0
            self.root.ids.count_label.text = "0"

            self.control_dict["category_lock"] = False
            self.root.ids.category_lock_icon.icon = "lock-open"
            self.root.ids.category_lock_icon.color = self.dim_gray

            self.control_dict["news_count_lock"] = False
            self.root.ids.count_lock_icon.icon = "lock-open"
            self.root.ids.count_lock_icon.color = self.dim_gray

            self.root.ids.content_label.text = ""
        
    
    def load_gesture_image(self, dt):
        
        frame = self.cam.get_frame()

        frame = self.detector.detect_hands(frame)
        landmarks_dict = self.detector.get_landmark_dict()

        if(SignDetector.detect_right_one(landmarks_dict)):

            if(not self.gesture_control_dict["current_gesture_lock"]):
                self.gesture_control_dict["current_gesture"] = f"1. {self.right_hand_gesture_map[1]}" 
        
        elif(SignDetector.detect_right_two(landmarks_dict)):
            
            if(not self.gesture_control_dict["current_gesture_lock"]):
                self.gesture_control_dict["current_gesture"] = f"2. {self.right_hand_gesture_map[2]}"
        
        elif(SignDetector.detect_right_three(landmarks_dict)):
            
            if(not self.gesture_control_dict["current_gesture_lock"]):
                self.gesture_control_dict["current_gesture"] = f"3. {self.right_hand_gesture_map[3]}"
        
        elif(SignDetector.detect_right_four(landmarks_dict)):
            
            if(not self.gesture_control_dict["current_gesture_lock"]):
                self.gesture_control_dict["current_gesture"] = f"4. {self.right_hand_gesture_map[4]}"
        
        elif(SignDetector.detect_right_five(landmarks_dict)):
            
            if(not self.gesture_control_dict["current_gesture_lock"]):
                self.gesture_control_dict["current_gesture"] = f"5. {self.right_hand_gesture_map[5]}"
        
        
        elif(SignDetector.detect_right_thumbs_up(landmarks_dict)):

            if(self.gesture_control_dict["current_gesture"] is not None):
                self.gesture_control_dict["current_gesture_lock"] = True

                self.root.ids.action_lock_icon.icon = "lock"
                self.root.ids.action_lock_icon.color = self.theme_color_dark

        elif(SignDetector.detect_right_thumbs_down(landmarks_dict)):

            self.gesture_control_dict["current_gesture_lock"] = False

            self.root.ids.action_lock_icon.icon = "lock-open"
            self.root.ids.action_lock_icon.color = self.dim_gray

        if(SignDetector.detect_left_one(landmarks_dict)):
            
            if(not self.gesture_control_dict["current_gesture_lock"]):
                self.gesture_control_dict["current_gesture"] = f"6. {self.left_hand_gesture_map[1]}"

        elif(SignDetector.detect_left_two(landmarks_dict)):
            
            if(not self.gesture_control_dict["current_gesture_lock"]):
                self.gesture_control_dict["current_gesture"] = f"7. {self.left_hand_gesture_map[2]}"

        elif(SignDetector.detect_left_three(landmarks_dict)):
            
            if(not self.gesture_control_dict["current_gesture_lock"]):
                self.gesture_control_dict["current_gesture"] = f"8. {self.left_hand_gesture_map[3]}"        
        
        elif(SignDetector.detect_left_thumbs_up(landmarks_dict)):

            if(self.gesture_control_dict["current_gesture"] is not None):
                self.gesture_control_dict["current_gesture_lock"] = True

                self.root.ids.action_lock_icon.icon = "lock"
                self.root.ids.action_lock_icon.color = self.theme_color_dark
        
        elif(SignDetector.detect_left_thumbs_down(landmarks_dict)):

            self.gesture_control_dict["current_gesture_lock"] = False

            self.root.ids.action_lock_icon.icon = "lock-open"
            self.root.ids.action_lock_icon.color = self.dim_gray
        

        self.root.ids.action_label.text = str(self.gesture_control_dict["current_gesture"])

        # Minimize
        if(self.gesture_control_dict["current_gesture_lock"] and self.gesture_control_dict["current_gesture"] == f"1. {self.right_hand_gesture_map[1]}"):
            
            # pag.hotkey('win', 'down')
            # pag.hotkey('win', 'down')

            active_window_title = pgw.getActiveWindowTitle()
            if(active_window_title == "Touchless"):
                Window.minimize()
            else:
                app = pwa.Application(backend = "uia").connect(title = active_window_title)
                dlg = app.window(title = active_window_title)
                dlg.minimize()

            self.gesture_control_dict["current_gesture"] = None
            self.gesture_control_dict["current_gesture_lock"] = False

            self.root.ids.action_lock_icon.icon = "lock-open"
            self.root.ids.action_lock_icon.color = self.dim_gray

        # Restore
        elif(self.gesture_control_dict["current_gesture_lock"] and self.gesture_control_dict["current_gesture"] == f"2. {self.right_hand_gesture_map[2]}"):
            
            # pag.hotkey('win', 'up')
            # pag.hotkey('win', 'up')

            active_window_title = pgw.getActiveWindowTitle()
            if(active_window_title == "Touchless"):
                pass
            else:
                app = pwa.Application(backend = "uia").connect(title = active_window_title)
                dlg = app.window(title = active_window_title)
                dlg.restore()

            self.gesture_control_dict["current_gesture"] = None
            self.gesture_control_dict["current_gesture_lock"] = False

            self.root.ids.action_lock_icon.icon = "lock-open"
            self.root.ids.action_lock_icon.color = self.dim_gray

        # Maximize
        elif(self.gesture_control_dict["current_gesture_lock"] and self.gesture_control_dict["current_gesture"] == f"3. {self.right_hand_gesture_map[3]}"):
            
            active_window_title = pgw.getActiveWindowTitle()
            if(active_window_title == "Touchless"):
                Window.maximize()
            else:
                app = pwa.Application(backend = "uia").connect(title = active_window_title)
                dlg = app.window(title = active_window_title)
                dlg.maximize()

            self.gesture_control_dict["current_gesture"] = None
            self.gesture_control_dict["current_gesture_lock"] = False

            self.root.ids.action_lock_icon.icon = "lock-open"
            self.root.ids.action_lock_icon.color = self.dim_gray
        
        # Close
        elif(self.gesture_control_dict["current_gesture_lock"] and self.gesture_control_dict["current_gesture"] == f"4. {self.right_hand_gesture_map[4]}"):

            active_window_title = pgw.getActiveWindowTitle()
            if(active_window_title == "Touchless"):
                self.stop()
            else:
                app = pwa.Application(backend = "uia").connect(title = active_window_title)
                dlg = app.window(title = active_window_title)
                dlg.close()

            self.gesture_control_dict["current_gesture"] = None
            self.gesture_control_dict["current_gesture_lock"] = False

            self.root.ids.action_lock_icon.icon = "lock-open"
            self.root.ids.action_lock_icon.color = self.dim_gray
        
        # Task Switch
        elif(self.gesture_control_dict["current_gesture_lock"] and self.gesture_control_dict["current_gesture"] == f"5. {self.right_hand_gesture_map[5]}"):

            pag.hotkey('alt', 'esc')
            
            self.gesture_control_dict["current_gesture"] = None
            self.gesture_control_dict["current_gesture_lock"] = False

            self.root.ids.action_lock_icon.icon = "lock-open"
            self.root.ids.action_lock_icon.color = self.dim_gray
        
        # Cursor
        elif(self.gesture_control_dict["current_gesture_lock"] and self.gesture_control_dict["current_gesture"] == f"6. {self.left_hand_gesture_map[1]}"):
            
            try:
                if(landmarks_dict["right"]["tt"][0] < landmarks_dict["right"]["it"][0]):
                    x = round(landmarks_dict["right"]["it"][0] * self.scaling_factor_x)
                    y = round(landmarks_dict["right"]["it"][1] * self.scaling_factor_y)
                    pag.moveTo(x, y)
                    # self.root.ids.gesture_label.text = f"(x -> {x}, y -> {y})"
            except:
                pass
            
            # Left Click
            try:
                if(not self.gesture_control_dict["left_click_lock"] and landmarks_dict["right"]["it"][1] > landmarks_dict["right"]["im"][1]):
                    self.gesture_control_dict["left_click_lock"] = True
                    
                    self.root.ids.sub_action_label.text = "Left Click"
                    self.root.ids.sub_action_lock_icon.icon = "lock"
                    self.root.ids.sub_action_lock_icon.color = self.theme_color_dark
            except:
                pass
            
            
            try:        
                if(self.gesture_control_dict["left_click_lock"] and landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["im"][1]):
                    pag.click()
                    self.gesture_control_dict["left_click_lock"] = False
                    
                    self.root.ids.sub_action_label.text = "None"
                    self.root.ids.sub_action_lock_icon.icon = "lock-open"
                    self.root.ids.sub_action_lock_icon.color = self.dim_gray
                
            except:
                pass
            
            # Right Click
            try:
                if(not self.gesture_control_dict["right_click_lock"] and landmarks_dict["right"]["mt"][1] > landmarks_dict["right"]["mm"][1]):
                    self.gesture_control_dict["right_click_lock"] = True
                    
                    self.root.ids.sub_action_label.text = "Right Click"
                    self.root.ids.sub_action_lock_icon.icon = "lock"
                    self.root.ids.sub_action_lock_icon.color = self.theme_color_dark
            except:
                pass
            
            try:        
                if(self.gesture_control_dict["right_click_lock"] and landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["mm"][1]):
                    pag.rightClick()
                    self.gesture_control_dict["right_click_lock"] = False
                    
                    self.root.ids.sub_action_label.text = "None"
                    self.root.ids.sub_action_lock_icon.icon = "lock-open"
                    self.root.ids.sub_action_lock_icon.color = self.dim_gray
                
            except:
                pass
        
        # Volume Control
        elif(self.gesture_control_dict["current_gesture_lock"] and self.gesture_control_dict["current_gesture"] == f"7. {self.left_hand_gesture_map[2]}"):
            
            try:
                
                p1 = (landmarks_dict["right"]["it"][0], landmarks_dict["right"]["it"][1])
                p2 = (landmarks_dict["right"]["tt"][0], landmarks_dict["right"]["tt"][1])
                d = Utils.distance(p1, p2)




                # Define min and max distances based on your testing (adjust as needed)
                min_d = 30  # Minimum distance (fingers close)
                max_d = 280  # Maximum distance (fingers spread)

                normalized_d = (d - min_d) / (max_d - min_d)
                normalized_d = max(0, min(1, normalized_d))  # Clamp to [0, 1]
                
                # current = volume.GetMasterVolumeLevelScalar() * 100
                # print(current)

                self.volume.SetMasterVolumeLevelScalar(normalized_d, None)
            
            except:
                pass
        
        elif(self.gesture_control_dict["current_gesture_lock"] and self.gesture_control_dict["current_gesture"] == f"8. {self.left_hand_gesture_map[3]}"):
            
            pag.hotkey("space")
            self.gesture_control_dict["current_gesture"] = None
            self.gesture_control_dict["current_gesture_lock"] = False

            self.root.ids.action_lock_icon.icon = "lock-open"
            self.root.ids.action_lock_icon.color = self.dim_gray
        
            
        buffer = cv2.flip(frame, 0).tostring()
        texture = Texture.create(size = (frame.shape[1], frame.shape[0]), colorfmt = "bgr")
        texture.blit_buffer(buffer, colorfmt = "bgr", bufferfmt = "ubyte")
        self.root.ids.gesture_camera.texture = texture
    
    def gesture_camera_switch(self):

        if(self.root.ids.gesture_camera_switch.active):
            self.load_gesture_image_event = Clock.schedule_interval(self.load_gesture_image, 1/self.frame_rate)

            if(self.root.ids.camera_switch.active):
                self.root.ids.camera_switch.active = False

        else:
            self.load_gesture_image_event.cancel()
            self.root.ids.gesture_camera.reload()
    
    def temp(self):
        self.root.transition = MDSlideTransition()
        self.root.transition.direction = "right"
        self.root.current = "home"

    def build(self):
        self.title = "Touchless"
        return Builder.load_string(UI)
    
    def on_start(self):
        
        # self.signing_you_in()
        if(DEBUG):
            self.fps_monitor_start()

if(__name__ == "__main__"):
    App().run()
