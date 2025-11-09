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