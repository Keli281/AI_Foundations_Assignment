import matplotlib.pyplot as plt
import numpy as np
from tensorflow import keras

# Load the data and trained model
print("Loading MNIST dataset...")
mnist = keras.datasets.mnist
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# Normalize
x_train = x_train.astype("float32") / 255
x_test = x_test.astype("float32") / 255

# Load your trained model (create a new one for demo)
model = keras.Sequential([
    keras.layers.Flatten(input_shape=(28, 28)),
    keras.layers.Dense(128, activation='relu'),
    keras.layers.Dense(10, activation='softmax')
])

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.fit(x_train, y_train, epochs=3, verbose=0)  # Quick training for demo

# Make predictions on test images
predictions = model.predict(x_test)
predicted_classes = np.argmax(predictions, axis=1)

# Display 20 test images with their predictions
fig, axes = plt.subplots(4, 5, figsize=(12, 10))
axes = axes.ravel()

for i in range(20):
    axes[i].imshow(x_test[i], cmap='gray')
    color = 'green' if predicted_classes[i] == y_test[i] else 'red'
    axes[i].set_title(f'True: {y_test[i]}\nPred: {predicted_classes[i]}', color=color)
    axes[i].axis('off')

plt.suptitle('MNIST Digit Classification Results (Green=Correct, Red=Wrong)', fontsize=16)
plt.tight_layout()
plt.savefig('mnist_results.png', dpi=150, bbox_inches='tight')
plt.show()

print("\n✅ Visualization saved as 'mnist_results.png'")
print(f"Test Accuracy: {model.evaluate(x_test, y_test, verbose=0)[1]:.4f}")