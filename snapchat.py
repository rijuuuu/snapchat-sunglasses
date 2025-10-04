import cv2
import cvzone as cz

faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

sunglass = cv2.imread("sunglass.png",cv2.IMREAD_UNCHANGED)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    faces = faceCascade.detectMultiScale(gray, 1.1 , 5)
    for (x, y, w, h) in faces:
        
        roiGray = gray[y:y+h, x:x+w]
        roiColor = frame[y:y+h, x:x+w]
        
        sh = round((600*w)/930)
        sunglassResized = cv2.resize(sunglass, (w, sh), interpolation=cv2.INTER_CUBIC)
        cz.overlayPNG(roiColor,sunglassResized,[0,10])
        
    cv2.imshow("Snapchat", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()