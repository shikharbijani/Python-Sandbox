import numpy as np
import cv2

cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()
    width=int(cap.get(3))
    height=int(cap.get(4))

    frame=cv2.flip(frame, 1)

    img=cv2.line(frame, (0,0),(width,height), (255,0,0),10) #(source,start,end,color,thickness)
    img=cv2.line(img, (0,height),(width,0), (0,0,255),10)
    img=cv2.rectangle(img, (100,100),(200,200),(128,128,0),5)
    img=cv2.circle(img,(300,300),60,(0,0,255),2) #(source,center,radius,color,thickness)

    font=cv2.FONT_ITALIC
    img=cv2.putText(img,"The Goat",(200,height-10),font,2,(0,0,0),5, cv2.LINE_AA) #(source,text,bottom_left_position,font,font_scale,color,thickness,line_type)

    cv2.imshow("Cam",img)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()