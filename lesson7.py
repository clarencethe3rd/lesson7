import cv2,time
import numpy as np
vid = cv2.VideoCapture("vid.mov")
time.sleep(1)
bg = cv2.imread("images/bg.png")
bg = cv2.resize(bg,(1578,1024))
while (vid.isOpened()):
    return_val, img = vid.read()
    if not return_val:
        break
    print(img)
    hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    lower_green = np.array([35,100,100])
    upper_green = np.array([85,255,255])
    mask1 = cv2.inRange(hsv,lower_green,upper_green)
    mask1 = cv2.morphologyEx(mask1,cv2.MORPH_OPEN,np.ones((3,3),np.uint8),iterations=2)
    mask1 = cv2.dilate(mask1, np.ones((1,1),np.uint8),iterations=1)
    mask2 = cv2.bitwise_not(mask1)
    result1 = cv2.bitwise_and(bg,bg,mask=mask1)
    result2 = cv2.bitwise_and(img,img,mask=mask2)
    final_output = cv2.addWeighted(result1,1,result2,1,0)
    cv2.imshow("image", final_output)
    k = cv2.waitKey(10)
    if k == 27:
        break
    