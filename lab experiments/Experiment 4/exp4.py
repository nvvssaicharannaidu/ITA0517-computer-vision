import cv2
import matplotlib.pyplot as plt
from pathlib import Path

img = cv2.imread(str(Path(__file__).with_name("image.jpg")))

if img is None:
    print("Image not found. Check the file name and folder.")
else:
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    red, green, blue = cv2.split(rgb)

    channels = [red, green, blue]
    names = ["Red", "Green", "Blue"]
    colors = ["red", "green", "blue"]

    fig, axes = plt.subplots(2, 3, figsize=(12, 7))

    for i in range(3):
        axes[0, i].imshow(channels[i], cmap="gray", vmin=0, vmax=255)
        axes[0, i].set_title(names[i] + " Channel")
        axes[0, i].axis("off")

        hist = cv2.calcHist([channels[i]], [0], None, [256], [0, 256])
        axes[1, i].plot(hist, color=colors[i])
        axes[1, i].set_title(names[i] + " Histogram")
        axes[1, i].set_xlabel("Pixel intensity")
        axes[1, i].set_ylabel("Pixel count")

    plt.tight_layout()
    plt.show()
