import cv2
a = cv2.imread("images/parrot.jfif",1)
cv2.imshow("Parrot",a)
B,G,R = cv2.split(a)
cv2.imshow("Blue Saturations",B)
cv2.imshow("Green saturations",G)
cv2.imshow("Red saturations",R)
cv2.waitKey(0)
cv2.destroyAllWindows()

