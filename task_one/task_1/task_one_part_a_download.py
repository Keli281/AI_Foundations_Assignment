# Task One (a): Download and load MNIST Dataset

from tensorflow import keras
import numpy as np

print("=" * 50)
print("Task 1(a): Downloading MNIST Dataset")
print("=" * 50)

# Download and load the MNIST dataset
print("\nDownloading MNIST dataset from TensorFlow servers...")
mnist = keras.datasets.mnist
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# Display dataset information
print("\nDataset successfully downloaded and loaded!")
print(f"\nTraining set:")
print(f"  - Images shape: {x_train.shape}")
print(f"  - Labels shape: {y_train.shape}")
print(f"  - Number of images: {x_train.shape[0]}")
print(f"  - Image dimensions: {x_train.shape[1]} x {x_train.shape[2]} pixels")

print(f"\nTest set:")
print(f"  - Images shape: {x_test.shape}")
print(f"  - Labels shape: {y_test.shape}")
print(f"  - Number of images: {x_test.shape[0]}")

print(f"\nDigit range: {np.min(y_train)} to {np.max(y_train)}")
print("The dataset contains digits 0 through 9.")

print("\n✓ Task 1(a) Complete: MNIST dataset downloaded and loaded successfully!")