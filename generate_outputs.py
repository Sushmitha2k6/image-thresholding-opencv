import os
import cv2
import numpy as np

os.environ['MPLCONFIGDIR'] = r'C:\Users\LENOVO\.gemini\antigravity\brain\b768dafa-3595-483f-97f3-a6502a8b1ef6\scratch'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

repo_dir = r'C:\Users\LENOVO\.gemini\antigravity\scratch\image-thresholding-opencv'
assets_dir = os.path.join(repo_dir, 'assets')
os.makedirs(assets_dir, exist_ok=True)

src_img = r'C:\Users\LENOVO\.gemini\antigravity\brain\b768dafa-3595-483f-97f3-a6502a8b1ef6\.user_uploaded\media_1796180217544_8049bd57.png'
dest_img = os.path.join(repo_dir, 'input.jpg')

img = cv2.imread(src_img)
print('Image shape:', img.shape)
cv2.imwrite(dest_img, img)
cv2.imwrite(os.path.join(assets_dir, 'input.jpg'), img)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 1. Original Grayscale Image
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale Image")
plt.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_1_original_grayscale.png'), bbox_inches='tight', dpi=150)
plt.close()

# 2. Global Thresholding
ret, global_thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.imshow(gray, cmap="gray")
plt.title("Original Grayscale Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(global_thresh, cmap="gray")
plt.title("Global Thresholding (T = 127)")
plt.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_2_global_thresholding.png'), bbox_inches='tight', dpi=150)
plt.close()

# 3. Adaptive Thresholding
adaptive_mean = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                      cv2.THRESH_BINARY, 11, 2)

adaptive_gaussian = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                          cv2.THRESH_BINARY, 11, 2)

plt.figure(figsize=(15, 5))
plt.subplot(1, 3, 1)
plt.imshow(gray, cmap="gray")
plt.title("Original Grayscale Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(adaptive_mean, cmap="gray")
plt.title("Adaptive Mean Thresholding")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(adaptive_gaussian, cmap="gray")
plt.title("Adaptive Gaussian Thresholding")
plt.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_3_adaptive_thresholding.png'), bbox_inches='tight', dpi=150)
plt.close()

# 4. Otsu's Thresholding
otsu_value, otsu_thresh = cv2.threshold(gray, 0, 255,
                                        cv2.THRESH_BINARY + cv2.THRESH_OTSU)
print("Optimal threshold value found by Otsu:", otsu_value)

plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.imshow(gray, cmap="gray")
plt.title("Original Grayscale Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(otsu_thresh, cmap="gray")
plt.title(f"Otsu's Thresholding (T = {otsu_value:.0f})")
plt.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(assets_dir, 'output_4_otsu_thresholding.png'), bbox_inches='tight', dpi=150)
plt.close()

print("All thresholding outputs generated successfully!")
