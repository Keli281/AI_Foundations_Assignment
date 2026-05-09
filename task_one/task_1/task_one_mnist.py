import numpy as np
import matplotlib.pyplot as plt
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.metrics import classification_report

# Load the dataset
print("Loading MNIST dataset...")
mnist = keras.datasets.mnist
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# Normalize the images (scale pixel values from 0-255 to 0-1)
x_train = x_train.astype("float32") / 255
x_test = x_test.astype("float32") / 255

# Build the neural network model
print("Building the model...")
model = keras.Sequential([
    layers.Flatten(input_shape=(28, 28)),  # Convert 2D images to 1D
    layers.Dense(128, activation='relu'),  # Hidden layer with 128 neurons
    layers.Dense(10, activation='softmax')  # Output layer (10 digits)
])

# Compile the model
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Train the model
print("Training the model...")
history = model.fit(x_train, y_train, epochs=5, batch_size=32, validation_split=0.2, verbose=1)

# Evaluate on test data
print("\nEvaluating on test data...")
test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)
print(f"Test accuracy: {test_accuracy:.4f}")

# Make predictions
predictions = model.predict(x_test)
predicted_classes = np.argmax(predictions, axis=1)

# Show classification report
print("\nClassification Report:")
print(classification_report(y_test, predicted_classes))

print("\nTask One Complete! The model can distinguish digits 0-9.")