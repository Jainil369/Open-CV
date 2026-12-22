import cv2
import os
j = "c:/Users/Nilesh Patel/OneDrive - Park High School/Desktop/JainilPythonCode/Open CV/Folder"
a = cv2.imread("images/apples.jfif",0)
cv2.imshow("Apples",a)
cv2.waitKey(0)
cv2.destroyAllWindows()
os.chdir(j)
cv2.imwrite("gray_apples.png",a)
