import cv2 as cv
import mediapipe as mp
import pyautogui as pa
import numpy as np
import time

# --- INIT ---
SW, SH = pa.size()
WC, HC = 640, 480 
FR = 100 
SMF = 7
pX, pY = 0, 0
cX, cY = 0, 0
DLY = 0.3

cap = cv.VideoCapture(0)
cap.set(cv.CAP_PROP_FRAME_WIDTH, WC)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, HC)

mpH = mp.solutions.hands
H = mpH.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.5)
mpD = mp.solutions.drawing_utils

IXT = 8
TT = 4

# --- FN ---
def GLC(hLM, lID, wC, hC):
    if not hLM:
        return None
    
    lm = hLM.landmark[lID]
    x = int(lm.x * wC)
    y = int(lm.y * hC)
    return x, y

def CG(p1, p2, cTH=40):
    if p1 and p2:
        d = np.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
        return d < cTH
    return False

# --- LOOP ---
while cap.isOpened():
    s, img = cap.read()
    if not s:
        continue

    img = cv.flip(img, 1) 
    iRGB = cv.cvtColor(img, cv.COLOR_BGR2RGB)
    res = H.process(iRGB)

    cv.rectangle(img, (FR, FR), (WC - FR, HC - FR), (255, 0, 255), 2)
    
    if res.multi_hand_landmarks:
        hLM = res.multi_hand_landmarks[0]
        mpD.draw_landmarks(img, hLM, mpH.HAND_CONNECTIONS)
        
        iTC = GLC(hLM, IXT, WC, HC)
        tTC = GLC(hLM, TT, WC, HC)

        if iTC:
            x1, y1 = iTC
            cv.circle(img, (x1, y1), 10, (255, 0, 255), cv.FILLED)

            # MAP - X-axis output range is REVERSED: (SW, 0) instead of (0, SW)
            x2 = np.interp(x1, (FR, WC - FR), (SW, 0)) 
            y2 = np.interp(y1, (FR, HC - FR), (0, SH))

            # SMOOTH
            cX = pX + (x2 - pX) / SMF
            cY = pY + (y2 - pY) / SMF

            # MOVE
            pa.moveTo(cX, cY)
            pX, pY = cX, cY
            
            # CLICK CHECK
            if tTC:
                if CG(iTC, tTC):
                    cv.line(img, iTC, tTC, (0, 255, 0), 3)
                    pa.click()
                    time.sleep(DLY)

    cv.imshow("AIM", img)
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()