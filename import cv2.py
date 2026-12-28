import cv2
import numpy as np
from picamera2 import Picamera2

picam2 = Picamera2()
picam2.configure(
    picam2.create_video_configuration(
        main={"format": "RGB888", "size": (640, 480)}
    )
)
picam2.start()

ix,iy,k=200,200,1
def onMouse(event, x,y, flag, param):
    global ix,iy,k
    if event == cv2.EVENT_LBUTTONDOWN:
        print("left button is down")
        ix,iy = x,y
        k=-1

cv2.namedWindow("window")
cv2.setMouseCallback("window", onMouse)


while True:
    frm = cv2.cvtColor(picam2.capture_array(), cv2.COLOR_RGB2BGR)

    cv2.imshow("window", frm)

    if cv2.waitKey(1) == 27 or k==-1:
        old_gray = cv2.cvtColor(frm,cv2.COLOR_BGR2GRAY)
        cv2.destroyAllWindows()
        break

old_pts=np.array([ix,iy], dtype='float32').reshape(-1,1,2)
mask= np.zeros_like(frm)

while True:
    frame2 = cv2.cvtColor(picam2.capture_array(), cv2.COLOR_RGB2BGR)

    new_gray = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)

    new_pts,status,err= cv2.calcOpticalFlowPyrLK(old_gray, new_gray, old_pts, None, maxLevel=1, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 15, 0.08))
    x, y = new_pts.ravel()
    cv2.circle(mask, (int(x), int(y)), 2, (0,255,0), 2)

    combined=cv2.addWeighted(frame2,0.7,mask,0.3,0.1)

    cv2.imshow("new win", mask) 
    cv2.imshow("wind", combined)

    old_gray=new_gray.copy()
    old_pts =new_pts.copy()
    
    if cv2.waitKey(1) == 27:
        picam2.stop()
        cv2.destroyAllWindows()
        break

