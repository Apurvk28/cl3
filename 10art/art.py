# Neural Style Transfer using Deep Learning

import tensorflow as tf
import tensorflow_hub as hub
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# -----------------------------------
# FUNCTION TO LOAD IMAGE
# -----------------------------------

def load_image(image_path):

    # Open image
    img = Image.open(image_path)

    # Resize image
    img = img.resize((256, 256))

    # Convert image to array
    img = np.array(img)

    # Normalize pixel values
    img = img / 255.0

    # Convert to float32
    img = img.astype(np.float32)

    # Add batch dimension
    img = img[np.newaxis, :]

    return img

# -----------------------------------
# LOAD CONTENT IMAGE
# -----------------------------------

content_image = load_image("content.jpg")

# -----------------------------------
# LOAD STYLE IMAGE
# -----------------------------------

style_image = load_image("style.jpg")

# -----------------------------------
# LOAD PRE-TRAINED MODEL
# -----------------------------------

model = hub.load(
    'https://tfhub.dev/google/magenta/arbitrary-image-stylization-v1-256/2'
)

# -----------------------------------
# APPLY STYLE TRANSFER
# -----------------------------------

stylized_image = model(
    tf.constant(content_image),
    tf.constant(style_image)
)[0]

# -----------------------------------
# DISPLAY RESULTS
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

# Stylized Output Image
plt.subplot(1, 3, 3)
plt.title("Stylized Image")
plt.imshow(stylized_image[0])
plt.axis('off')

plt.show()