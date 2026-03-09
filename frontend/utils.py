import math

class Utils:

    @staticmethod
    def distance(P, Q):
        
        x1 = P[0]
        y1 = P[1]
        x2 = Q[0]
        y2 = Q[1]

        dist = (((x2 - x1) ** 2) + ((y2 - y1) ** 2)) ** 0.5
        return dist

    @staticmethod
    def angle_between_two_lines(P1, P2, Q1, Q2):
    
        v1 = (P2[0] - P1[0], P2[1] - P1[1])
        v2 = (Q2[0] - Q1[0], Q2[1] - Q1[1])
        
        dot_product = v1[0] * v2[0] + v1[1] * v2[1]
        mag_v1 = math.sqrt(v1[0] ** 2 + v1[1] ** 2)
        mag_v2 = math.sqrt(v2[0] ** 2 + v2[1] ** 2)
        
        angle_rad = math.acos(dot_product / (mag_v1 * mag_v2))
        angle_deg = math.degrees(angle_rad)
        
        return angle_deg