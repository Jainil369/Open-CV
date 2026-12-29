import cv2
import os
j = "c:/Users/Nilesh Patel/OneDrive - Park High School/Desktop/JainilPythonCode/Open CV/Folder"
a = cv2.imread("images/apples.jfif",1)
cv2.imshow("Apples",a)
os.chdir(j)
cv2.imwrite("apples.png",a)
b = cv2.imread("apples.png",0)
cv2.imshow("GrayApples",b)
os.chdir(j)
cv2.imwrite("Gray_apples.png",b)
cv2.waitKey(0)
cv2.destroyAllWindows()
