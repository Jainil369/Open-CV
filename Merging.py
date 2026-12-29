import cv2

a = cv2.imread("images/Beach.jpg",1)
b = cv2.imread("images/Man.jpg",1)
c = cv2.addWeighted(a,0.7,b,0.3,0)
cv2.imshow("Pic",c)
cv2.waitKey(0)
cv2.destroyAllWindows()
d = cv2.subtract(a,b)
cv2.imshow("apples",d)
cv2.waitKey(0)
cv2.destroyAllWindows()