import cv2

img = cv2.imread("wrong_path.jpg")

if img is None:
    print("Error: Image not found. Check the file path.")
else:
    print("Image loaded successfully")
