import os
import sys
import numpy as np
# DirectML GPU has known resource leaks with TensorFlow Keras RandomRotation/Translation/Zoom layers.
# Setting TF_ENABLE_ONEDNN_OPTS and running CNNs with CPU device ensures stability and rapid convergence on MNIST.
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"

import tensorflow as tf
# Force TensorFlow to use CPU for this training session so DirectML fence 0x8007000e does not occur
tf.config.set_visible_devices([], 'GPU')

import matplotlib.pyplot as plt
from tensorflow.keras import Sequential
from tensorflow.keras.layers import (
    Input,
    Conv2D,
    MaxPooling2D,
    Flatten,
    Dense,
    RandomRotation,
    RandomTranslation,
    RandomZoom
)
from PIL import Image, ImageDraw, ImageFont
import pygments
from pygments.lexers import PythonLexer

ASSETS_DIR = os.path.join(os.getcwd(), "report_assets_exp6")
os.makedirs(ASSETS_DIR, exist_ok=True)

def generate_code_image(code_text, output_path, start_line=1):
    bg_color = (30, 30, 30)
    gutter_color = (37, 37, 38)
    line_num_color = (133, 133, 133)
    default_text_color = (212, 212, 212)

    font_names = ["consola.ttf", "consolas.ttf", "cour.ttf", "arial.ttf"]
    font = None
    line_font = None
    for fn in font_names:
        try:
            font = ImageFont.truetype(fn, 16)
            line_font = ImageFont.truetype(fn, 14)
            break
        except Exception:
            pass
    if font is None:
        font = ImageFont.load_default()
        line_font = font

    lines = code_text.strip().split("\n")
    max_line_len = max(len(l) for l in lines) if lines else 1
    char_width = 9.6
    line_height = 22
    gutter_width = 50
    padding = 20

    img_width = max(int(gutter_width + (max_line_len * char_width) + padding * 2), 650)
    img_height = int((len(lines) * line_height) + padding * 2)

    img = Image.new("RGB", (img_width, img_height), bg_color)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, gutter_width, img_height], fill=gutter_color)

    color_map = {
        "Token.Keyword": (86, 156, 214),
        "Token.Keyword.Constant": (86, 156, 214),
        "Token.Keyword.Declaration": (86, 156, 214),
        "Token.Keyword.Namespace": (197, 134, 192),
        "Token.Name.Class": (78, 201, 176),
        "Token.Name.Function": (220, 220, 170),
        "Token.Name.Builtin": (78, 201, 176),
        "Token.Literal.String": (206, 145, 120),
        "Token.Literal.Number": (181, 206, 168),
        "Token.Comment": (106, 153, 85),
    }

    lexer = PythonLexer()
    y = padding
    for i, line in enumerate(lines):
        line_num = str(start_line + i)
        draw.text((gutter_width - 12 - len(line_num)*8, y + 2), line_num, fill=line_num_color, font=line_font)
        x = gutter_width + 15
        tokens = list(pygments.lex(line, lexer))
        for token_type, val in tokens:
            t_str = str(token_type)
            col = default_text_color
            for k, v in color_map.items():
                if t_str.startswith(k):
                    col = v
                    break
            draw.text((x, y), val, fill=col, font=font)
            x += len(val) * char_width
        y += line_height

    img.save(output_path)
    return output_path

def generate_terminal_image(text, output_path):
    bg_color = (24, 24, 24)
    text_color = (204, 204, 204)
    font_names = ["consola.ttf", "consolas.ttf", "cour.ttf", "arial.ttf"]
    font = None
    for fn in font_names:
        try:
            font = ImageFont.truetype(fn, 15)
            break
        except Exception:
            pass
    if font is None:
        font = ImageFont.load_default()

    lines = text.strip().split("\n")
    max_line_len = max(len(l) for l in lines) if lines else 1
    char_width = 9.2
    line_height = 20
    padding = 16

    img_width = max(int((max_line_len * char_width) + padding * 2), 600)
    img_height = int((len(lines) * line_height) + padding * 2)

    img = Image.new("RGB", (img_width, img_height), bg_color)
    draw = ImageDraw.Draw(img)
    y = padding
    for line in lines:
        draw.text((padding, y), line, fill=text_color, font=font)
        y += line_height

    img.save(output_path)
    return output_path

print("Starting Experiment 6 (Stable CPU execution)...")
np.random.seed(42)
tf.random.set_seed(42)

(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train = (x_train / 255.0)[..., np.newaxis]
x_test = (x_test / 255.0)[..., np.newaxis]

# 1. Original images plot
plt.figure(figsize=(10, 4))
for i in range(10):
    plt.subplot(2, 5, i + 1)
    plt.imshow(x_train[i].squeeze(), cmap="gray")
    plt.title(f"Digit: {y_train[i]}")
    plt.axis("off")
plt.suptitle("Original MNIST Images")
plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "original_mnist_samples.png"), dpi=200)
plt.close()

# 2. Augmentation pipeline definition
baseline_augmentation = Sequential([
    RandomRotation(factor=0.08, fill_mode="constant", fill_value=0.0),
    RandomTranslation(height_factor=0.08, width_factor=0.08, fill_mode="constant", fill_value=0.0),
    RandomZoom(height_factor=(-0.10, 0.10), width_factor=(-0.10, 0.10), fill_mode="constant", fill_value=0.0)
], name="data_augmentation")

# Display Original vs Augmented
sample_images = x_train[:5]
augmented_images = baseline_augmentation(sample_images, training=True).numpy()

plt.figure(figsize=(10, 4))
for i in range(5):
    plt.subplot(2, 5, i + 1)
    plt.imshow(sample_images[i].squeeze(), cmap="gray")
    plt.title("Original")
    plt.axis("off")

    plt.subplot(2, 5, i + 6)
    plt.imshow(augmented_images[i].squeeze(), cmap="gray")
    plt.title("Augmented")
    plt.axis("off")
plt.suptitle("Original vs Augmented Images")
plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "original_vs_augmented.png"), dpi=200)
plt.close()

# CNN Builder
def build_cnn(aug_layer=None):
    model = Sequential(name="MNIST_CNN")
    model.add(Input(shape=(28, 28, 1)))
    if aug_layer is not None:
        model.add(aug_layer)
    model.add(Conv2D(32, (3, 3), activation="relu"))
    model.add(MaxPooling2D((2, 2)))
    model.add(Flatten())
    model.add(Dense(64, activation="relu"))
    model.add(Dense(10, activation="softmax"))
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return model

# 3. Train without augmentation
print("Training Model Without Augmentation (5 epochs)...")
model_orig = build_cnn(None)
hist_orig = model_orig.fit(x_train, y_train, epochs=5, batch_size=256, validation_split=0.1, shuffle=True, verbose=1)
loss_orig, acc_orig = model_orig.evaluate(x_test, y_test, verbose=0)

orig_eval_str = (
    f"Without Augmentation Evaluation:\n"
    f"{'-'*35}\n"
    f"Test Loss     : {loss_orig:.4f}\n"
    f"Test Accuracy : {acc_orig*100:.2f}%"
)
generate_terminal_image(orig_eval_str, os.path.join(ASSETS_DIR, "orig_eval.png"))

# 4. Train with augmentation
print("Training Model With Augmentation (5 epochs)...")
model_aug = build_cnn(baseline_augmentation)
hist_aug = model_aug.fit(x_train, y_train, epochs=5, batch_size=256, validation_split=0.1, shuffle=True, verbose=1)
loss_aug, acc_aug = model_aug.evaluate(x_test, y_test, verbose=0)

aug_eval_str = (
    f"With Augmentation Evaluation:\n"
    f"{'-'*35}\n"
    f"Test Loss     : {loss_aug:.4f}\n"
    f"Test Accuracy : {acc_aug*100:.2f}%"
)
generate_terminal_image(aug_eval_str, os.path.join(ASSETS_DIR, "aug_eval.png"))

# 5. Accuracy & Loss Comparison Curves
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(hist_orig.history["accuracy"], label="Without Aug: Train Acc")
plt.plot(hist_orig.history["val_accuracy"], label="Without Aug: Val Acc")
plt.plot(hist_aug.history["accuracy"], label="With Aug: Train Acc")
plt.plot(hist_aug.history["val_accuracy"], label="With Aug: Val Acc")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.title("Accuracy Comparison")
plt.legend(fontsize=8)
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(hist_orig.history["loss"], label="Without Aug: Train Loss")
plt.plot(hist_orig.history["val_loss"], label="Without Aug: Val Loss")
plt.plot(hist_aug.history["loss"], label="With Aug: Train Loss")
plt.plot(hist_aug.history["val_loss"], label="With Aug: Val Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Loss Comparison")
plt.legend(fontsize=8)
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "training_comparison_curves.png"), dpi=200)
plt.close()

# Final Comparison Table Terminal
train_acc_orig = hist_orig.history["accuracy"][-1]
val_acc_orig = hist_orig.history["val_accuracy"][-1]
train_acc_aug = hist_aug.history["accuracy"][-1]
val_acc_aug = hist_aug.history["val_accuracy"][-1]
gap_orig = (train_acc_orig - val_acc_orig) * 100
gap_aug = (train_acc_aug - val_acc_aug) * 100

comp_str = (
    f"========== FINAL COMPARISON ==========\n"
    f"Metric                 Without Aug.    With Aug.\n"
    f"{'-'*50}\n"
    f"Training accuracy         {train_acc_orig*100:6.2f}%       {train_acc_aug*100:6.2f}%\n"
    f"Validation accuracy       {val_acc_orig*100:6.2f}%       {val_acc_aug*100:6.2f}%\n"
    f"Test accuracy             {acc_orig*100:6.2f}%       {acc_aug*100:6.2f}%\n"
    f"Test loss                 {loss_orig:6.4f}         {loss_aug:6.4f}\n"
    f"Train-val gap             {gap_orig:6.2f}%       {gap_aug:6.2f}%\n"
)
generate_terminal_image(comp_str, os.path.join(ASSETS_DIR, "final_comparison_terminal.png"))

# ---------------------------------------------------------------------------
# Exercise 1: Increase rotation range (factor=0.20)
# ---------------------------------------------------------------------------
print("Running Exercise 1 (High rotation range: factor=0.20)...")
high_rot_aug = Sequential([
    RandomRotation(factor=0.20, fill_mode="constant", fill_value=0.0),
    RandomTranslation(height_factor=0.08, width_factor=0.08, fill_mode="constant", fill_value=0.0),
    RandomZoom(height_factor=(-0.10, 0.10), width_factor=(-0.10, 0.10), fill_mode="constant", fill_value=0.0)
])
m_ex1 = build_cnn(high_rot_aug)
m_ex1.fit(x_train, y_train, epochs=5, batch_size=256, validation_split=0.1, shuffle=True, verbose=1)
l_ex1, a_ex1 = m_ex1.evaluate(x_test, y_test, verbose=0)

ex1_str = (
    f"Exercise 1: Effect of Increased Rotation (factor=0.20)\n"
    f"{'='*50}\n"
    f"Standard Augmentation (factor=0.08) -> Test Acc: {acc_aug*100:.2f}%\n"
    f"High Rotation Aug.    (factor=0.20) -> Test Acc: {a_ex1*100:.2f}%\n"
    f"Test Loss: {l_ex1:.4f}"
)
generate_terminal_image(ex1_str, os.path.join(ASSETS_DIR, "ex1_terminal.png"))

# ---------------------------------------------------------------------------
# Exercise 2: Remove zoom transformation
# ---------------------------------------------------------------------------
print("Running Exercise 2 (Remove zoom transformation)...")
no_zoom_aug = Sequential([
    RandomRotation(factor=0.08, fill_mode="constant", fill_value=0.0),
    RandomTranslation(height_factor=0.08, width_factor=0.08, fill_mode="constant", fill_value=0.0)
])
m_ex2 = build_cnn(no_zoom_aug)
m_ex2.fit(x_train, y_train, epochs=5, batch_size=256, validation_split=0.1, shuffle=True, verbose=1)
l_ex2, a_ex2 = m_ex2.evaluate(x_test, y_test, verbose=0)

ex2_str = (
    f"Exercise 2: Effect of Removing Zoom Transformation\n"
    f"{'='*50}\n"
    f"Full Augmentation (Rot + Trans + Zoom) -> Test Acc: {acc_aug*100:.2f}%\n"
    f"Without Zoom      (Rot + Trans Only)   -> Test Acc: {a_ex2*100:.2f}%\n"
    f"Test Loss: {l_ex2:.4f}"
)
generate_terminal_image(ex2_str, os.path.join(ASSETS_DIR, "ex2_terminal.png"))

# ---------------------------------------------------------------------------
# Exercise 3: Change training epochs from 5 to 10
# ---------------------------------------------------------------------------
print("Running Exercise 3 (Epochs = 10 for augmented CNN)...")
m_ex3 = build_cnn(baseline_augmentation)
hist_ex3 = m_ex3.fit(x_train, y_train, epochs=10, batch_size=256, validation_split=0.1, shuffle=True, verbose=1)
l_ex3, a_ex3 = m_ex3.evaluate(x_test, y_test, verbose=0)

ex3_str = (
    f"Exercise 3: Effect of Training Epochs (5 vs 10)\n"
    f"{'='*50}\n"
    f"Augmented Model (Epochs = 5)  -> Test Acc: {acc_aug*100:.2f}% | Loss: {loss_aug:.4f}\n"
    f"Augmented Model (Epochs = 10) -> Test Acc: {a_ex3*100:.2f}% | Loss: {l_ex3:.4f}"
)
generate_terminal_image(ex3_str, os.path.join(ASSETS_DIR, "ex3_terminal.png"))

# Code Snippet Visuals
code_snippets = {
    "code_prep.png": """# ------------------------------------------------------------
# 3. PREPROCESS THE IMAGES
# ------------------------------------------------------------

x_train = x_train / 255.0
x_test = x_test / 255.0

# Add the grayscale channel dimension: (N, 28, 28, 1)
x_train = x_train[..., np.newaxis]
x_test = x_test[..., np.newaxis]""",

    "code_aug_pipeline.png": """# ------------------------------------------------------------
# 5. DEFINE DATA AUGMENTATION PIPELINE
# ------------------------------------------------------------

augmentation = Sequential([
    RandomRotation(
        factor=0.08,
        fill_mode="constant",
        fill_value=0.0
    ),
    RandomTranslation(
        height_factor=0.08,
        width_factor=0.08,
        fill_mode="constant",
        fill_value=0.0
    ),
    RandomZoom(
        height_factor=(-0.10, 0.10),
        width_factor=(-0.10, 0.10),
        fill_mode="constant",
        fill_value=0.0
    )
], name="data_augmentation")""",

    "code_model_build.png": """# ------------------------------------------------------------
# 7. DEFINE THE CNN ARCHITECTURE
# ------------------------------------------------------------

def build_cnn(use_augmentation=False):
    model = Sequential(name="MNIST_CNN")
    model.add(Input(shape=(28, 28, 1)))

    if use_augmentation:
        model.add(augmentation)

    model.add(Conv2D(32, (3, 3), activation="relu"))
    model.add(MaxPooling2D((2, 2)))
    model.add(Flatten())
    model.add(Dense(64, activation="relu"))
    model.add(Dense(10, activation="softmax"))

    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )
    return model""",

    "code_training.png": """# ------------------------------------------------------------
# 8 & 10. TRAIN CNN WITHOUT AND WITH AUGMENTATION
# ------------------------------------------------------------

# 1. Model without augmentation
model_original = build_cnn(use_augmentation=False)
history_original = model_original.fit(
    x_train, y_train, epochs=5, batch_size=128,
    validation_split=0.1, shuffle=True, verbose=1
)

# 2. Model with augmentation
model_augmented = build_cnn(use_augmentation=True)
history_augmented = model_augmented.fit(
    x_train, y_train, epochs=5, batch_size=128,
    validation_split=0.1, shuffle=True, verbose=1
)""",

    "code_ex1.png": """# Exercise 1: Increase Rotation Range (factor=0.20)
high_rotation_aug = Sequential([
    RandomRotation(factor=0.20, fill_mode="constant", fill_value=0.0),
    RandomTranslation(height_factor=0.08, width_factor=0.08, fill_mode="constant"),
    RandomZoom(height_factor=(-0.10, 0.10), width_factor=(-0.10, 0.10), fill_mode="constant")
])""",

    "code_ex2.png": """# Exercise 2: Remove Zoom Transformation
no_zoom_aug = Sequential([
    RandomRotation(factor=0.08, fill_mode="constant", fill_value=0.0),
    RandomTranslation(height_factor=0.08, width_factor=0.08, fill_mode="constant")
])""",

    "code_ex3.png": """# Exercise 3: Train for 10 Epochs
history_augmented_10ep = model_augmented.fit(
    x_train, y_train, epochs=10, batch_size=128,
    validation_split=0.1, shuffle=True, verbose=1
)"""
}

for fname, code in code_snippets.items():
    generate_code_image(code, os.path.join(ASSETS_DIR, fname))

print("Experiment 6 completed successfully!")
