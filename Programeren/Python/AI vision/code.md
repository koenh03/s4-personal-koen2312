## AI Vision2

#### Assignment 1

```

import torch
import torchvision
from torchsummary import summary
import numpy as np
import cv2
from sklearn.metrics import confusion_matrix


class BiggerCNN(torch.nn.Module):
    def __init__(self):
        super(BiggerCNN, self).__init__()
        self.conv1 = torch.nn.Conv2d(in_channels=1, out_channels=32, kernel_size=3, padding=1)
        self.pool = torch.nn.MaxPool2d(kernel_size=2, stride=2)
        self.fc1 = torch.nn.Linear(32 * 14 * 14, 256)  # Hidden layer
        self.fc2 = torch.nn.Linear(256, 10)


    def forward(self, x):
        x = self.pool(torch.relu(self.conv1(x)))
        x = x.view(-1, 32 * 14 * 14)
        x = self.fc1(x)
        return x
    
class SimpleCNN(torch.nn.Module):
    def __init__(self):
        super(SimpleCNN, self).__init__()
        self.conv1 = torch.nn.Conv2d(in_channels=1, out_channels=8, kernel_size=3, padding=1)
        self.pool = torch.nn.MaxPool2d(kernel_size=2, stride=2)
        self.fc1 = torch.nn.Linear(8 * 14 * 14, 128)  # Hidden layer
        self.fc2 = torch.nn.Linear(128, 10)

    def forward(self, x):
        x = self.pool(torch.relu(self.conv1(x)))
        x = x.view(-1, 8 * 14 * 14)
        x = self.fc1(x)
        return x

class SmallerCNN(torch.nn.Module):
    def __init__(self):
        super(SmallerCNN, self).__init__()
        self.conv1 = torch.nn.Conv2d(in_channels=1, out_channels=4, kernel_size=3, padding=1)
        self.pool = torch.nn.MaxPool2d(kernel_size=2, stride=2)
        self.fc1 = torch.nn.Linear(4 * 14 * 14, 64)  # Hidden layer
        self.fc2 = torch.nn.Linear(64, 10)

    def forward(self, x):
        x = self.pool(torch.relu(self.conv1(x)))
        x = x.view(-1, 4 * 14 * 14)
        x = self.fc1(x)
        return x

print('----------------------------------------------------------------------------------------------')
print(' We gebruiken de dataset van MNIST. Google op MNIST, en kijk bij pictures.')
print(' Loading dataset.....')

# Load MNIST dataset
transform = torchvision.transforms.Compose(
    [torchvision.transforms.ToTensor(), torchvision.transforms.Normalize((0.5,), (0.5,))])
trainset = torchvision.datasets.MNIST(root="./data", train=True, download=True, transform=transform)
testset = torchvision.datasets.MNIST(root="./data", train=False, download=True, transform=transform)

print(' De trainset is opgebouwd uit:')
print(trainset)
print(' De testset is opgebouwd uit:')
print(testset)

trainloader = torch.utils.data.DataLoader(trainset, batch_size=256, shuffle=True)
testloader = torch.utils.data.DataLoader(testset, batch_size=1000, shuffle=False)  # Large batch for confusion matrix

print('----------------------------------------------------------------------------------------------')
print(' De trainset bestaat uit ', len(trainloader), ' batches van 256 cijfers')
print(' De testset bestaat uit ', len(testloader), ' batches van 1000 cijfers')

# Initialize model, loss, and optimizer
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = BiggerCNN().to(device)
criterion = torch.nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

print('----------------------------------------------------------------------------------------------')
print(' Het model: ')
summary(model, input_size=(1, 28, 28))
print('----------------------------------------------------------------------------------------------')
print(' Of simpeler geprint: ')
print(model)

# Train for 20 epochs
print('----------------------------------------------------------------------------------------------')
print(" Starten met de training...")

train_loss = []
test_loss = []
for epoch in range(20):
    trainloss = 0.0
    model.train()  # Set model to training mode
    for images, labels in trainloader:
        images, labels = images.to(device), labels.to(device)

        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        trainloss += loss.item() * images.size(0)
        # Print the loss on the training set
    trainloss /= len(trainloader.dataset)
    print(f"Epoch [{epoch + 1}/20] Training Loss: {trainloss:.4f}")
    train_loss.append(trainloss)

    # Validate the model on the test set
    model.eval()  # Set model to evaluation mode
    testloss = 0.0
    with torch.no_grad():
        for images, labels in testloader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            loss = criterion(outputs, labels)
            testloss += loss.item() * images.size(0)  # Accumulate test loss

    # Compute the average test loss
    testloss /= len(testloader.dataset)
    print(f"Epoch [{epoch + 1}/20] Test Loss: {testloss:.4f}")
    test_loss.append(testloss)

print(" Training compleet.")
print('train loss : ', train_loss)
print('test loss : ', test_loss)

# Test the trained model and compute confusion matrix
model.eval()
all_preds = []
all_labels = []

with torch.no_grad():
    for images, labels in testloader:
        images, labels = images.to(device), labels.to(device)
        outputs = model(images)
        _, predicted = torch.max(outputs, 1)

        all_preds.extend(predicted.cpu().numpy())
        all_labels.extend(labels.cpu().numpy())

# Compute confusion matrix
conf_matrix = confusion_matrix(all_labels, all_preds)

print('----------------------------------------------------------------------------------------------')
print(" De Confusion Matrix:\n", conf_matrix)

# Calculate accuracy
# Sum the diagonal elements (correctly classified instances)
correct_predictions = np.sum(np.diag(conf_matrix))
# Total number of instances
total_instances = np.sum(conf_matrix)
# Accuracy calculation
accuracy = correct_predictions / total_instances
print(' De accuracy :', accuracy)


def imshow(text_img, img):
    img = img.squeeze().cpu().numpy()  # Remove the batch dimension and convert to numpy
    img = (img * 255).astype(np.uint8)  # Rescale to 0-255
    cv2.imshow(text_img, img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# Test the trained model and compute confusion matrix
model.eval()
all_preds = []
all_labels = []
test_images, test_labels = next(iter(testloader))  # Take a batch from testloader

with torch.no_grad():
    outputs = model(test_images.to(device))
    _, predicted = torch.max(outputs, 1)

print('----------------------------------------------------------------------------------------------')
print(' De foute voorspellingen ')
# Display wrong predictions
for i in range(300):
    if predicted[i] != test_labels[i]:  # If prediction is wrong
        print(f'Image {i} - True Label: {test_labels[i].item()}, Predicted: {predicted[i].item()}')
        imshow(f'Image {i} - True Label: {test_labels[i].item()}, Predicted: {predicted[i].item()}      ',
               test_images[i])

```
![](media/Confusion%20Matrix%20Bigger.png)</br>
BiggerCNN </br>

![](media/Confusion%20Matrix%20Simple.png)</br>
SimpleCNN </br>

![](media/Confusion%20Matrix%20Smaller.png)</br>
SmallerCNN </br>



#### Assignment 2

| AI | Bedrijf | Land | Data opslaan |
|--|--|--|--|
| Copiolot | Microsoft | America | - |
| ChatGPT | OpenAI | America | - |
| Mistral.ai | Mistral AI | France | - |
| Gemini | Google | America | - |

#### Assignment 3

```

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, classification_report
from tensorflow.keras import datasets, layers, models
from tensorflow.keras.utils import to_categorical

# 1. Load and preprocess data
(train_images, train_labels), (test_images, test_labels) = datasets.fashion_mnist.load_data()
class_names = ['T-shirt/top', 'Trouser', 'Pullover', 'Dress', 'Coat',
               'Sandal', 'Shirt', 'Sneaker', 'Bag', 'Ankle boot']

# Normalize to [0,1] and reshape for CNN
train_images = train_images.reshape((60000, 28, 28, 1)) / 255.0
test_images = test_images.reshape((10000, 28, 28, 1)) / 255.0

# One-hot encode labels
train_labels_cat = to_categorical(train_labels)
test_labels_cat = to_categorical(test_labels)

# 2. Build CNN model
model = models.Sequential([
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')
])

# 3. Compile and train
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

history = model.fit(train_images, train_labels_cat, epochs=10,
                    validation_data=(test_images, test_labels_cat), verbose=2)

# 4. Plot learning curve
plt.figure(figsize=(12, 4))

# Accuracy
plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='Train Acc')
plt.plot(history.history['val_accuracy'], label='Val Acc')
plt.title('Accuracy over epochs')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()

# Loss
plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='Train Loss')
plt.plot(history.history['val_loss'], label='Val Loss')
plt.title('Loss over epochs')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()

plt.tight_layout()
plt.show()

# 5. Confusion Matrix
predictions = model.predict(test_images)
y_pred = np.argmax(predictions, axis=1)

cm = confusion_matrix(test_labels, y_pred)

plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=class_names, yticklabels=class_names)
plt.title('Confusion Matrix')
plt.ylabel('True Label')
plt.xlabel('Predicted Label')
plt.show()

# Optional: print classification report
print(classification_report(test_labels, y_pred, target_names=class_names))

```
![](media/Confusion%20matrix.png)</br>


#### Assignment 4

```

import tensorflow as tf
from tensorflow.keras import layers

print(tf.__version__)

# Image dimensions
BATCH_SIZE = 32
IMG_SIZE = (150, 150)

train_dir = 'data/dataset/train'
val_dir = 'data/dataset/val'

train_ds = tf.keras.utils.image_dataset_from_directory(
    train_dir,
    validation_split=0.0,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="categorical"  # for multi-class, use "binary" for 2 classes
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    val_dir,
    validation_split=0.0,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="categorical"
)

AUTOTUNE = tf.data.AUTOTUNE

train_ds = train_ds.cache().shuffle(1000).prefetch(buffer_size=AUTOTUNE)
val_ds = val_ds.cache().prefetch(buffer_size=AUTOTUNE)

model = tf.keras.Sequential([
    layers.Rescaling(1./255, input_shape=(150, 150, 3)),
    layers.Conv2D(32, 3, activation='relu'),
    layers.MaxPooling2D(),
    layers.Conv2D(64, 3, activation='relu'),
    layers.MaxPooling2D(),
    layers.Conv2D(128, 3, activation='relu'),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dropout(0.5),
    layers.Dense(train_ds.element_spec[1].shape[-1], activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',  # 'binary_crossentropy' for 2 classes
    metrics=['accuracy']
)

history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=10
)

model.save("car.h5")
```
