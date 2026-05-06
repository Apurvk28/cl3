# Neural Style Transfer using TensorFlow

import tensorflow as tf
import tensorflow_hub as hub
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# -----------------------------------
# LOAD IMAGE FUNCTION
# -----------------------------------

def load_image(path):

    img = Image.open(path)

    img = img.resize((256, 256))

    img = np.array(img) / 255.0

    img = img.astype(np.float32)

    img = img[np.newaxis, :]

    return img

# -----------------------------------
# LOAD CONTENT AND STYLE IMAGES
# -----------------------------------

content_image = load_image("content.jpg")

style_image = load_image("style.jpg")

# -----------------------------------
# LOAD PRE-TRAINED STYLE TRANSFER MODEL
# -----------------------------------

model = hub.load(
    'https://tfhub.dev/google/magenta/arbitrary-image-stylization-v1-256/2'
)

# -----------------------------------
# APPLY NEURAL STYLE TRANSFER
# -----------------------------------

stylized_image = model(
    tf.constant(content_image),
    tf.constant(style_image)
)[0]

# -----------------------------------
# DISPLAY IMAGES
# -----------------------------------

plt.figure(figsize=(12, 4))

# Content Image
plt.subplot(1, 3, 1)
plt.title("Content Image")
plt.imshow(content_image[0])
plt.axis('off')

# Style Image
plt.subplot(1, 3, 2)
plt.title("Style Image")
plt.imshow(style_image[0])
plt.axis('off')

# Stylized Output
plt.subplot(1, 3, 3)
plt.title("Stylized Image")
plt.imshow(stylized_image[0])
plt.axis('off')

plt.show()