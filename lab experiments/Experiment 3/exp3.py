import cv2
import matplotlib.pyplot as plt
from pathlib import Path

img = cv2.imread(str(Path(__file__).with_name("image.jpg")))

if img is None:
    print("Image not found. Check the file name and folder.")
else:
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    size = (img.shape[1] // 2, img.shape[0] // 2)

    nearest = cv2.resize(rgb, size, interpolation=cv2.INTER_NEAREST)
    bilinear = cv2.resize(rgb, size, interpolation=cv2.INTER_LINEAR)
    bicubic = cv2.resize(rgb, size, interpolation=cv2.INTER_CUBIC)

    images = [rgb, gray, nearest, bilinear, bicubic]
    titles = ["Original", "Grayscale", "Nearest Neighbour",
              "Bilinear", "Bicubic"]

    fig, axes = plt.subplots(2, 3, figsize=(12, 7))

    for i in range(5):
        axes.flat[i].imshow(images[i], cmap="gray")
        axes.flat[i].set_title(titles[i])
        axes.flat[i].axis("off")

    axes.flat[5].axis("off")
    plt.tight_layout()
    plt.show()
