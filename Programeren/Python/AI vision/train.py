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