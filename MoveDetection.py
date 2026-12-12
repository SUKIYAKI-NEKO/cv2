import cv2
import numpy as np
from datetime import datetime

def Time()->None:
    now=datetime()
    print(now)
    return
def MoveDetection(frame,avg,avg_float):
    blur=cv2.blur(frame,(5,5)) #模糊
    diff=cv2.absdiff(avg,blur) #差異
    gray=cv2.cvtColor(diff,cv2.COLOR_BGR2GRAY) #灰階
    r,thresh=cv2.threshold(gray,50,255,cv2.THRESH_BINARY) #二值化
    kernel=np.ones((5,5),np.uint8) #開閉運算
    thresh=cv2.morphologyEx(thresh,cv2.MORPH_OPEN,kernel)
    thresh=cv2.morphologyEx(thresh,cv2.MORPH_CLOSE,kernel)
    contours,r1=cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE) #
    cv2.accumulateWeighted(blur,avg_float,0.05)
    avg=cv2.convertScaleAbs(avg_float)
    return contours,avg


def OpenTheCamera() ->None:
    detect=False
    cap=cv2.VideoCapture(0)
    print(cap.isOpened())
    width=cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    height=cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH,width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT,height)
    ret,frame=cap.read()
    avg=cv2.blur(frame,(5,5))
    avg_float=np.float32(avg)
    while True:
        ret,frame=cap.read()
        contours,avg=MoveDetection(frame,avg,avg_float)
        if detect is True :cv2.drawContours(frame,contours,-1,(0,255,255),2)
        if(contours and detect ):
            text="Warning!"
            cv2.putText(frame,text,(30,80),cv2.FONT_HERSHEY_SIMPLEX,2.5,(0,0,255),1,cv2.LINE_AA)
        cv2.imshow('nowframe',frame)
        key=cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        if key == ord('p'):
            detect=not detect
    cap.release()
    return

def main() -> None:
    OpenTheCamera()
    cv2.destroyAllWindows()
    return
if __name__ == "__main__":
    main()
