import cv2

img = cv2.imread("image.jpg")

if img is None:
    print("Error: Image not loaded")
else:
    height, width, channels = img.shape
    print("Width:", width)
    print("Height:", height)
    print("Channels:", channels)
