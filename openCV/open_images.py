import cv2

img=cv2.imread('laf.jpg',1)
img=cv2.resize(img,(0,0),fx=0.5,fy=0.5) #(image object,(widht,height),orignal_size*fx,orignal_size*fy)
# img=cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# cv2.imwrite("new_laf.jpeg",img)

cv2.imshow("LaFerrari",img)
cv2.waitKey(0)
cv2.destroyWindow()