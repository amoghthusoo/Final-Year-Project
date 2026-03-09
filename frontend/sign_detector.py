class SignDetector:

    @staticmethod
    def detect_left_one(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["im"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["il"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["ib"][1] and 
                
                # all other finger tips below index finger tip
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["mt"][1] and                 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["rt"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["w"][1] and 

                # all other finger tips below index lower point
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["mt"][1] and                 
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["rt"][1] and 
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["tt"][1] and 

                # thumb inside
                ((landmarks_dict["left"]["it"][0] > landmarks_dict["left"]["pt"][0] and landmarks_dict["left"]["it"][0] > landmarks_dict["left"]["tt"][0]) or
                (landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["pt"][0] and landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["tt"][0]))

            ):
                return True

            else:
                return False
        
        except:
            return False
    
    @staticmethod
    def detect_left_two(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["im"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["il"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["ib"][1] and 
                
                # middle finger should be straight
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["mm"][1] and 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["ml"][1] and 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["mb"][1] and 

                # ring, pinky and thumb tips below index finger tip             
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["rt"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["w"][1] and 
                
                # ring, pinky and thumb tips below index middle tip
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["rt"][1] and 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["w"][1] and 
                
                # ring, pinky and thumb tips below index lower point
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["rt"][1] and 
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["tt"][1] and 
                
                # ring, pinky and thumb tips below middle lower point
                landmarks_dict["left"]["ml"][1] < landmarks_dict["left"]["rt"][1] and 
                landmarks_dict["left"]["ml"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["ml"][1] < landmarks_dict["left"]["tt"][1] and

                # thumb inside
                ((landmarks_dict["left"]["it"][0] > landmarks_dict["left"]["pt"][0] and landmarks_dict["left"]["it"][0] > landmarks_dict["left"]["tt"][0]) or
                (landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["pt"][0] and landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["tt"][0]))
            ):
                return True

            else:
                return False
        
        except:
            return False
        
    
    @staticmethod
    def detect_left_three(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["im"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["il"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["ib"][1] and 
                
                # middle finger should be straight
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["mm"][1] and 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["ml"][1] and 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["mb"][1] and 
                
                # ring finger should be straight
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["rm"][1] and 
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["rl"][1] and 
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["rb"][1] and 

                # pinky and thumb tips below index tip             
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["w"][1] and 
                
                # pinky and thumb tips below middle tip 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["w"][1] and 
                
                # pinky and thumb tips below ring tip 
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["w"][1] and 
                
                # pinky and thumb tips below index lower point
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["tt"][1] and 
                
                # pinky and thumb tips below middle lower point
                landmarks_dict["left"]["ml"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["ml"][1] < landmarks_dict["left"]["tt"][1] and
                
                # pinky and thumb tips below ring lower point
                landmarks_dict["left"]["rl"][1] < landmarks_dict["left"]["pt"][1] and   
                landmarks_dict["left"]["rl"][1] < landmarks_dict["left"]["tt"][1] and 

                # thumb inside
                ((landmarks_dict["left"]["it"][0] > landmarks_dict["left"]["pt"][0] and landmarks_dict["left"]["it"][0] > landmarks_dict["left"]["tt"][0]) or
                (landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["pt"][0] and landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["tt"][0]))

            ):
                return True

            else:
                return False
        
        except:
            return False
    
    @staticmethod
    def detect_left_four(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["im"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["il"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["ib"][1] and 
                
                # middle finger should be straight
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["mm"][1] and 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["ml"][1] and 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["mb"][1] and 
                
                # ring finger should be straight
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["rm"][1] and 
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["rl"][1] and 
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["rb"][1] and 
                
                # pinky finger should be straight
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["pm"][1] and 
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["pl"][1] and 
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["pb"][1] and 

                # thumb tip below index tip        
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["w"][1] and 
                
                # thumb tip below middle tip  
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["w"][1] and 
                
                # thumb tip below ring tip   
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["w"][1] and 
                
                # thumb tip below pinky tip   
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["w"][1] and 
                
                # thumb tip below index lower point
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["tt"][1] and 
                
                # thumb tip below middle lower point   
                landmarks_dict["left"]["ml"][1] < landmarks_dict["left"]["tt"][1] and
                
                # thumb tip below ring lower point   
                landmarks_dict["left"]["rl"][1] < landmarks_dict["left"]["tt"][1] and 
                
                # thumb tip below pinky lower point   
                landmarks_dict["left"]["pl"][1] < landmarks_dict["left"]["tt"][1] and 

                # thumb inside
                ((landmarks_dict["left"]["it"][0] > landmarks_dict["left"]["pt"][0] and landmarks_dict["left"]["it"][0] > landmarks_dict["left"]["tt"][0]) or
                (landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["pt"][0] and landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["tt"][0]))

            ):
                return True

            else:
                return False
        
        except:
            return False
    
    @staticmethod
    def detect_left_five(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["im"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["il"][1] and 
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["ib"][1] and 
                
                # middle finger should be straight
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["mm"][1] and 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["ml"][1] and 
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["mb"][1] and 
                
                # ring finger should be straight
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["rm"][1] and 
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["rl"][1] and 
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["rb"][1] and 
                
                # pinky finger should be straight
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["pm"][1] and 
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["pl"][1] and 
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["pb"][1] and 

                # thumb tip below index tip        
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["it"][1] < landmarks_dict["left"]["w"][1] and 
                
                # thumb tip below middle tip  
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["mt"][1] < landmarks_dict["left"]["w"][1] and 
                
                # thumb tip below ring tip   
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["rt"][1] < landmarks_dict["left"]["w"][1] and 
                
                # thumb tip below pinky tip   
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["tt"][1] and     
                landmarks_dict["left"]["pt"][1] < landmarks_dict["left"]["w"][1] and 
                
                # thumb tip below index lower point
                landmarks_dict["left"]["il"][1] < landmarks_dict["left"]["tt"][1] and 
                
                # thumb tip below middle lower point   
                landmarks_dict["left"]["ml"][1] < landmarks_dict["left"]["tt"][1] and
                
                # thumb tip below ring lower point   
                landmarks_dict["left"]["rl"][1] < landmarks_dict["left"]["tt"][1] and 
                
                # thumb tip below pinky lower point   
                landmarks_dict["left"]["pl"][1] < landmarks_dict["left"]["tt"][1]

            ):
                return True

            else:
                return False
        
        except:
            return False
    
    @staticmethod
    def detect_left_thumbs_up(landmarks_dict):

        try:
            if(
                # thumb should be straight upwards
                landmarks_dict["left"]["tt"][1] < landmarks_dict["left"]["tm"][1] and 
                landmarks_dict["left"]["tt"][1] < landmarks_dict["left"]["tl"][1] and 
                landmarks_dict["left"]["tt"][1] < landmarks_dict["left"]["tb"][1] and

                # all finger tips below the thumb tip
                landmarks_dict["left"]["tt"][1] < landmarks_dict["left"]["it"][1] and               
                landmarks_dict["left"]["tt"][1] < landmarks_dict["left"]["mt"][1] and               
                landmarks_dict["left"]["tt"][1] < landmarks_dict["left"]["rt"][1] and               
                landmarks_dict["left"]["tt"][1] < landmarks_dict["left"]["pt"][1] and 
                
                # all finger bases should be in the right of thumb tip
                landmarks_dict["left"]["tt"][0] < landmarks_dict["left"]["ib"][0] and               
                landmarks_dict["left"]["tt"][0] < landmarks_dict["left"]["mb"][0] and               
                landmarks_dict["left"]["tt"][0] < landmarks_dict["left"]["rb"][0] and               
                landmarks_dict["left"]["tt"][0] < landmarks_dict["left"]["pb"][0] and 

                # every finger tip should be in the left of its finger lower
                landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["il"][0] and
                landmarks_dict["left"]["mt"][0] < landmarks_dict["left"]["ml"][0] and 
                landmarks_dict["left"]["rt"][0] < landmarks_dict["left"]["rl"][0] and
                landmarks_dict["left"]["pt"][0] < landmarks_dict["left"]["pl"][0] 
            ):
                return True

            else:
                return False
        
        except:
            return False
    
    @staticmethod
    def detect_left_thumbs_down(landmarks_dict):

        try:
            if(
                # thumb should be straight downwards
                landmarks_dict["left"]["tt"][1] > landmarks_dict["left"]["tm"][1] and 
                landmarks_dict["left"]["tt"][1] > landmarks_dict["left"]["tl"][1] and 
                landmarks_dict["left"]["tt"][1] > landmarks_dict["left"]["tb"][1] and

                # all finger tips above the thumb tip
                landmarks_dict["left"]["tt"][1] > landmarks_dict["left"]["it"][1] and               
                landmarks_dict["left"]["tt"][1] > landmarks_dict["left"]["mt"][1] and               
                landmarks_dict["left"]["tt"][1] > landmarks_dict["left"]["rt"][1] and               
                landmarks_dict["left"]["tt"][1] > landmarks_dict["left"]["pt"][1] and 
                
                # all finger lowers should be in the right of thumb tip
                landmarks_dict["left"]["tt"][0] < landmarks_dict["left"]["il"][0] and               
                landmarks_dict["left"]["tt"][0] < landmarks_dict["left"]["ml"][0] and               
                landmarks_dict["left"]["tt"][0] < landmarks_dict["left"]["rl"][0] and               
                landmarks_dict["left"]["tt"][0] < landmarks_dict["left"]["pl"][0] and 

                # every finger tip should be in the left of its finger lower
                landmarks_dict["left"]["it"][0] < landmarks_dict["left"]["il"][0] and
                landmarks_dict["left"]["mt"][0] < landmarks_dict["left"]["ml"][0] and 
                landmarks_dict["left"]["rt"][0] < landmarks_dict["left"]["rl"][0] and
                landmarks_dict["left"]["pt"][0] < landmarks_dict["left"]["pl"][0] 
            ):
                return True

            else:
                return False
        
        except:
            return False
    


    #######################################################################################################################################################
    @staticmethod
    def detect_right_one(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["im"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["il"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["ib"][1] and 
                
                # all other finger tips below index finger tip
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["mt"][1] and                 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["rt"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["w"][1] and 

                # all other finger tips below index lower point
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["mt"][1] and                 
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["rt"][1] and 
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["tt"][1] and 

                # thumb inside
                ((landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["pt"][0] and landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["tt"][0]) or
                (landmarks_dict["right"]["it"][0] < landmarks_dict["right"]["pt"][0] and landmarks_dict["right"]["it"][0] < landmarks_dict["right"]["tt"][0]))

            ):
                return True

            else:
                return False
        
        except:
            return False
    
    @staticmethod
    def detect_right_two(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["im"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["il"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["ib"][1] and 
                
                # middle finger should be straight
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["mm"][1] and 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["ml"][1] and 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["mb"][1] and 

                # ring, pinky and thumb tips below index finger tip             
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["rt"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["w"][1] and 
                
                # ring, pinky and thumb tips below index middle tip
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["rt"][1] and 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["w"][1] and 
                
                # ring, pinky and thumb tips below index lower point
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["rt"][1] and 
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["tt"][1] and 
                
                # ring, pinky and thumb tips below middle lower point
                landmarks_dict["right"]["ml"][1] < landmarks_dict["right"]["rt"][1] and 
                landmarks_dict["right"]["ml"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["ml"][1] < landmarks_dict["right"]["tt"][1] and

                # thumb inside
                ((landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["pt"][0] and landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["tt"][0]) or
                (landmarks_dict["right"]["it"][0] < landmarks_dict["right"]["pt"][0] and landmarks_dict["right"]["it"][0] < landmarks_dict["right"]["tt"][0]))
            ):
                return True

            else:
                return False
        
        except:
            return False
        
    
    @staticmethod
    def detect_right_three(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["im"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["il"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["ib"][1] and 
                
                # middle finger should be straight
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["mm"][1] and 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["ml"][1] and 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["mb"][1] and 
                
                # ring finger should be straight
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["rm"][1] and 
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["rl"][1] and 
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["rb"][1] and 

                # pinky and thumb tips below index tip             
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["w"][1] and 
                
                # pinky and thumb tips below middle tip 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["w"][1] and 
                
                # pinky and thumb tips below ring tip 
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["w"][1] and 
                
                # pinky and thumb tips below index lower point
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["tt"][1] and 
                
                # pinky and thumb tips below middle lower point
                landmarks_dict["right"]["ml"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["ml"][1] < landmarks_dict["right"]["tt"][1] and
                
                # pinky and thumb tips below ring lower point
                landmarks_dict["right"]["rl"][1] < landmarks_dict["right"]["pt"][1] and   
                landmarks_dict["right"]["rl"][1] < landmarks_dict["right"]["tt"][1] and 

                # thumb inside
                ((landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["pt"][0] and landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["tt"][0]) or
                (landmarks_dict["right"]["it"][0] < landmarks_dict["right"]["pt"][0] and landmarks_dict["right"]["it"][0] < landmarks_dict["right"]["tt"][0]))

            ):
                return True

            else:
                return False
        
        except:
            return False
    
    @staticmethod
    def detect_right_four(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["im"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["il"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["ib"][1] and 
                
                # middle finger should be straight
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["mm"][1] and 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["ml"][1] and 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["mb"][1] and 
                
                # ring finger should be straight
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["rm"][1] and 
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["rl"][1] and 
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["rb"][1] and 
                
                # pinky finger should be straight
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["pm"][1] and 
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["pl"][1] and 
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["pb"][1] and 

                # thumb tip below index tip        
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["w"][1] and 
                
                # thumb tip below middle tip  
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["w"][1] and 
                
                # thumb tip below ring tip   
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["w"][1] and 
                
                # thumb tip below pinky tip   
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["w"][1] and 
                
                # thumb tip below index lower point
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["tt"][1] and 
                
                # thumb tip below middle lower point   
                landmarks_dict["right"]["ml"][1] < landmarks_dict["right"]["tt"][1] and
                
                # thumb tip below ring lower point   
                landmarks_dict["right"]["rl"][1] < landmarks_dict["right"]["tt"][1] and 
                
                # thumb tip below pinky lower point   
                landmarks_dict["right"]["pl"][1] < landmarks_dict["right"]["tt"][1] and 

                # thumb inside
                ((landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["pt"][0] and landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["tt"][0]) or
                (landmarks_dict["right"]["it"][0] < landmarks_dict["right"]["pt"][0] and landmarks_dict["right"]["it"][0] < landmarks_dict["right"]["tt"][0]))

            ):
                return True

            else:
                return False
        
        except:
            return False
    
    @staticmethod
    def detect_right_five(landmarks_dict):

        try:
            if(
                # index finger should be straight
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["im"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["il"][1] and 
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["ib"][1] and 
                
                # middle finger should be straight
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["mm"][1] and 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["ml"][1] and 
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["mb"][1] and 
                
                # ring finger should be straight
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["rm"][1] and 
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["rl"][1] and 
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["rb"][1] and 
                
                # pinky finger should be straight
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["pm"][1] and 
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["pl"][1] and 
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["pb"][1] and 

                # thumb tip below index tip        
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["it"][1] < landmarks_dict["right"]["w"][1] and 
                
                # thumb tip below middle tip  
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["mt"][1] < landmarks_dict["right"]["w"][1] and 
                
                # thumb tip below ring tip   
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["rt"][1] < landmarks_dict["right"]["w"][1] and 
                
                # thumb tip below pinky tip   
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["tt"][1] and     
                landmarks_dict["right"]["pt"][1] < landmarks_dict["right"]["w"][1] and 
                
                # thumb tip below index lower point
                landmarks_dict["right"]["il"][1] < landmarks_dict["right"]["tt"][1] and 
                
                # thumb tip below middle lower point   
                landmarks_dict["right"]["ml"][1] < landmarks_dict["right"]["tt"][1] and
                
                # thumb tip below ring lower point   
                landmarks_dict["right"]["rl"][1] < landmarks_dict["right"]["tt"][1] and 
                
                # thumb tip below pinky lower point   
                landmarks_dict["right"]["pl"][1] < landmarks_dict["right"]["tt"][1]

            ):
                return True

            else:
                return False
        
        except:
            return False
        
    @staticmethod
    def detect_right_thumbs_up(landmarks_dict):

        try:
            if(
                # thumb should be straight upwards
                landmarks_dict["right"]["tt"][1] < landmarks_dict["right"]["tm"][1] and 
                landmarks_dict["right"]["tt"][1] < landmarks_dict["right"]["tl"][1] and 
                landmarks_dict["right"]["tt"][1] < landmarks_dict["right"]["tb"][1] and

                # all finger tips below the thumb tip
                landmarks_dict["right"]["tt"][1] < landmarks_dict["right"]["it"][1] and               
                landmarks_dict["right"]["tt"][1] < landmarks_dict["right"]["mt"][1] and               
                landmarks_dict["right"]["tt"][1] < landmarks_dict["right"]["rt"][1] and               
                landmarks_dict["right"]["tt"][1] < landmarks_dict["right"]["pt"][1] and 
                
                # all finger bases should be in the left of thumb tip
                landmarks_dict["right"]["tt"][0] > landmarks_dict["right"]["ib"][0] and               
                landmarks_dict["right"]["tt"][0] > landmarks_dict["right"]["mb"][0] and               
                landmarks_dict["right"]["tt"][0] > landmarks_dict["right"]["rb"][0] and               
                landmarks_dict["right"]["tt"][0] > landmarks_dict["right"]["pb"][0] and 

                # every finger tip should be in the right of its finger lower
                landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["il"][0] and
                landmarks_dict["right"]["mt"][0] > landmarks_dict["right"]["ml"][0] and 
                landmarks_dict["right"]["rt"][0] > landmarks_dict["right"]["rl"][0] and
                landmarks_dict["right"]["pt"][0] > landmarks_dict["right"]["pl"][0] 
            ):
                return True

            else:
                return False
        
        except:
            return False
    
    @staticmethod
    def detect_right_thumbs_down(landmarks_dict):

        try:
            if(
                # thumb should be straight downward
                landmarks_dict["right"]["tt"][1] > landmarks_dict["right"]["tm"][1] and 
                landmarks_dict["right"]["tt"][1] > landmarks_dict["right"]["tl"][1] and 
                landmarks_dict["right"]["tt"][1] > landmarks_dict["right"]["tb"][1] and

                # all finger tips above the thumb tip
                landmarks_dict["right"]["tt"][1] > landmarks_dict["right"]["it"][1] and               
                landmarks_dict["right"]["tt"][1] > landmarks_dict["right"]["mt"][1] and               
                landmarks_dict["right"]["tt"][1] > landmarks_dict["right"]["rt"][1] and               
                landmarks_dict["right"]["tt"][1] > landmarks_dict["right"]["pt"][1] and 
                
                # all finger lowers should be in the left of thumb tip
                landmarks_dict["right"]["tt"][0] > landmarks_dict["right"]["il"][0] and               
                landmarks_dict["right"]["tt"][0] > landmarks_dict["right"]["ml"][0] and               
                landmarks_dict["right"]["tt"][0] > landmarks_dict["right"]["rl"][0] and               
                landmarks_dict["right"]["tt"][0] > landmarks_dict["right"]["pl"][0] and 

                # every finger tip should be in the right of its finger lower
                landmarks_dict["right"]["it"][0] > landmarks_dict["right"]["il"][0] and
                landmarks_dict["right"]["mt"][0] > landmarks_dict["right"]["ml"][0] and 
                landmarks_dict["right"]["rt"][0] > landmarks_dict["right"]["rl"][0] and
                landmarks_dict["right"]["pt"][0] > landmarks_dict["right"]["pl"][0] 
            ):
                return True

            else:
                return False
        
        except:
            return False