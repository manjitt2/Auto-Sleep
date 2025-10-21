import cv2
import time
import os
import platform

CASCADE_PATH = 'haarcascade_frontalface_default.xml'
SLEEP_DELAY = 5
FRAME_SKIP = 2

def system_sleep():
    commands = {
        "Windows": 'rundll32.exe powrprof.dll,SetSuspendState 0,1,0',
        "Darwin": 'pmset sleepnow',
        "Linux": 'systemctl suspend'
    }
    cmd = commands.get(platform.system())
    if cmd:
        os.system(cmd)

def find_cascade():
    paths = [CASCADE_PATH, cv2.data.haarcascades + CASCADE_PATH]
    return next((p for p in paths if os.path.isfile(p)), None)

def main():
    cascade_path = find_cascade()
    if not cascade_path:
        print(f"ERROR: '{CASCADE_PATH}' not found")
        return
    
    face_cascade = cv2.CascadeClassifier(cascade_path)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("ERROR: Cannot open webcam")
        return
    
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    absence_start = None
    person_present = False
    frame_count = 0
    
    print(f"Active. Sleep after {SLEEP_DELAY}s absence. Press 'q' to quit.\n")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                continue
            
            frame_count += 1
            if frame_count % FRAME_SKIP != 0:
                cv2.imshow('Presence Detector', frame)
                if cv2.waitKey(1) & 0xFF in [ord('q'), 27]:
                    break
                continue
            
            gray = cv2.equalizeHist(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
            faces = face_cascade.detectMultiScale(gray, 1.15, 5, minSize=(50, 50))
            
            if len(faces) > 0:
                if not person_present:
                    print(f"Present at {time.strftime('%H:%M:%S')}")
                    person_present = True
                absence_start = None
                
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(frame, f"ACTIVE | Faces: {len(faces)}", (10, 30),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            else:
                if person_present:
                    print(f"Absent at {time.strftime('%H:%M:%S')}")
                    person_present = False
                    absence_start = time.time()
                
                if absence_start:
                    elapsed = time.time() - absence_start
                    if elapsed >= SLEEP_DELAY:
                        print(f"Sleeping after {SLEEP_DELAY}s absence")
                        cap.release()
                        cv2.destroyAllWindows()
                        system_sleep()
                        return
                    
                    countdown = int(SLEEP_DELAY - elapsed) + 1
                    cv2.putText(frame, f"SLEEP IN: {countdown}s", (10, 30),
                              cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
                    cv2.putText(frame, "No presence!", (10, 80),
                              cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            
            cv2.imshow('Presence Detector', frame)
            if cv2.waitKey(1) & 0xFF in [ord('q'), 27]:
                break
            
    except KeyboardInterrupt:
        print("\nInterrupted")
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()