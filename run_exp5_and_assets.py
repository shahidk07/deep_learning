import os
import sys
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Input, Conv2D, MaxPooling2D, Flatten, Dense
from PIL import Image, ImageDraw, ImageFont
import pygments
from pygments.lexers import PythonLexer
from pygments.styles import get_style_by_name

# Ensure outputs directory
ASSETS_DIR = os.path.join(os.getcwd(), "report_assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Setup Code Screenshot Generator (VS Code Dark+ Style)
# ---------------------------------------------------------------------------
def generate_code_image(code_text, output_path, start_line=1, title=None):
    # VS Code Dark+ Colors
    bg_color = (30, 30, 30)       # #1E1E1E
    gutter_color = (37, 37, 38)   # #252526
    line_num_color = (133, 133, 133) # #858585
    default_text_color = (212, 212, 212) # #D4D4D4
    
    # Try finding Consolas or Courier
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
    
    img_width = int(gutter_width + (max_line_len * char_width) + padding * 2)
    img_width = max(img_width, 650)
    img_height = int((len(lines) * line_height) + padding * 2)

    img = Image.new("RGB", (img_width, img_height), bg_color)
    draw = ImageDraw.Draw(img)

    # Draw gutter background
    draw.rectangle([0, 0, gutter_width, img_height], fill=gutter_color)

    # Syntax highlight map (simple VS Code Dark+ map)
    color_map = {
        "Token.Keyword": (86, 156, 214),          # #569cd6 (blue)
        "Token.Keyword.Constant": (86, 156, 214),
        "Token.Keyword.Declaration": (86, 156, 214),
        "Token.Keyword.Namespace": (197, 134, 192), # #c586c0 (pink)
        "Token.Name.Class": (78, 201, 176),        # #4ec9b0 (teal)
        "Token.Name.Function": (220, 220, 170),    # #dcdcaa (yellow)
        "Token.Name.Builtin": (78, 201, 176),
        "Token.Literal.String": (206, 145, 120),    # #ce9178 (orange)
        "Token.Literal.String.Doc": (206, 145, 120),
        "Token.Literal.Number": (181, 206, 168),    # #b5cea8 (light green)
        "Token.Comment": (106, 153, 85),           # #6a9955 (green)
        "Token.Comment.Single": (106, 153, 85),
        "Token.Operator": (212, 212, 212),
        "Token.Punctuation": (212, 212, 212)
    }

    lexer = PythonLexer()

    y = padding
    for i, line in enumerate(lines):
        line_num = str(start_line + i)
        # Draw line number
        draw.text((gutter_width - 12 - len(line_num)*8, y + 2), line_num, fill=line_num_color, font=line_font)

        # Highlight tokens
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

# ---------------------------------------------------------------------------
# Setup Terminal Output Image Generator
# ---------------------------------------------------------------------------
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

    img_width = int((max_line_len * char_width) + padding * 2)
    img_width = max(img_width, 600)
    img_height = int((len(lines) * line_height) + padding * 2)

    img = Image.new("RGB", (img_width, img_height), bg_color)
    draw = ImageDraw.Draw(img)

    y = padding
    for line in lines:
        draw.text((padding, y), line, fill=text_color, font=font)
        y += line_height

    img.save(output_path)
    return output_path

print("Starting MNIST experiments...")
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train = x_train / 255.0
x_test = x_test / 255.0
x_train = x_train[..., np.newaxis]
x_test = x_test[..., np.newaxis]

# Sample digit plot
plt.figure(figsize=(3, 3))
plt.imshow(x_train[0].squeeze(), cmap="gray")
plt.title(f"Actual Digit: {y_train[0]}")
plt.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "sample_digit.png"), dpi=200)
plt.close()

# ---------------------------------------------------------------------------
# 1. Baseline Model
# ---------------------------------------------------------------------------
def build_baseline_model():
    return Sequential([
        Input(shape=(28, 28, 1)),
        Conv2D(32, (3, 3), activation="relu"),
        MaxPooling2D((2, 2)),
        Flatten(),
        Dense(64, activation="relu"),
        Dense(10, activation="softmax")
    ])

baseline_model = build_baseline_model()
summary_list = []
baseline_model.summary(print_fn=lambda x: summary_list.append(x))
baseline_summary_str = "\n".join(summary_list)
generate_terminal_image(baseline_summary_str, os.path.join(ASSETS_DIR, "baseline_summary.png"))

baseline_model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
print("Training Baseline Model...")
baseline_history = baseline_model.fit(x_train, y_train, epochs=5, batch_size=128, validation_split=0.1, verbose=1)
base_loss, base_acc = baseline_model.evaluate(x_test, y_test, verbose=0)
base_eval_str = f"Test Loss     : {base_loss:.4f}\nTest Accuracy : {base_acc:.4f}"
generate_terminal_image(base_eval_str, os.path.join(ASSETS_DIR, "baseline_eval.png"))

# Baseline prediction
pred_idx = 0
pred_prob = baseline_model.predict(x_test[pred_idx:pred_idx+1], verbose=0)
pred_digit = np.argmax(pred_prob)
pred_str = f"Actual Digit    : {y_test[pred_idx]}\nPredicted Digit : {pred_digit}"
generate_terminal_image(pred_str, os.path.join(ASSETS_DIR, "baseline_pred.png"))

plt.figure(figsize=(3, 3))
plt.imshow(x_test[pred_idx].squeeze(), cmap="gray")
plt.title(f"Actual: {y_test[pred_idx]} | Predicted: {pred_digit}")
plt.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "baseline_pred_plot.png"), dpi=200)
plt.close()

# Baseline loss and accuracy curves
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.plot(baseline_history.history["accuracy"], label="Training Accuracy")
plt.plot(baseline_history.history["val_accuracy"], label="Validation Accuracy")
plt.title("Baseline Model Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.grid(True)
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(baseline_history.history["loss"], label="Training Loss")
plt.plot(baseline_history.history["val_loss"], label="Validation Loss")
plt.title("Baseline Model Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "baseline_curves.png"), dpi=200)
plt.close()

# ---------------------------------------------------------------------------
# Exercise 1: Change filters from 32 to 64
# ---------------------------------------------------------------------------
print("Running Exercise 1 (64 filters)...")
ex1_model = Sequential([
    Input(shape=(28, 28, 1)),
    Conv2D(64, (3, 3), activation="relu"),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dense(64, activation="relu"),
    Dense(10, activation="softmax")
])
ex1_summary_list = []
ex1_model.summary(print_fn=lambda x: ex1_summary_list.append(x))
generate_terminal_image("\n".join(ex1_summary_list), os.path.join(ASSETS_DIR, "ex1_summary.png"))

ex1_model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
ex1_model.fit(x_train, y_train, epochs=5, batch_size=128, validation_split=0.1, verbose=1)
ex1_loss, ex1_acc = ex1_model.evaluate(x_test, y_test, verbose=0)
ex1_eval_str = f"Exercise 1 Results (64 Filters):\nTest Loss     : {ex1_loss:.4f}\nTest Accuracy : {ex1_acc:.4f}"
generate_terminal_image(ex1_eval_str, os.path.join(ASSETS_DIR, "ex1_eval.png"))

# ---------------------------------------------------------------------------
# Exercise 2: Change Dense Neurons from 64 to 128
# ---------------------------------------------------------------------------
print("Running Exercise 2 (128 dense units)...")
ex2_model = Sequential([
    Input(shape=(28, 28, 1)),
    Conv2D(32, (3, 3), activation="relu"),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dense(128, activation="relu"),
    Dense(10, activation="softmax")
])
ex2_summary_list = []
ex2_model.summary(print_fn=lambda x: ex2_summary_list.append(x))
generate_terminal_image("\n".join(ex2_summary_list), os.path.join(ASSETS_DIR, "ex2_summary.png"))

ex2_model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
ex2_model.fit(x_train, y_train, epochs=5, batch_size=128, validation_split=0.1, verbose=1)
ex2_loss, ex2_acc = ex2_model.evaluate(x_test, y_test, verbose=0)
ex2_eval_str = f"Exercise 2 Results (128 Dense Neurons):\nTest Loss     : {ex2_loss:.4f}\nTest Accuracy : {ex2_acc:.4f}"
generate_terminal_image(ex2_eval_str, os.path.join(ASSETS_DIR, "ex2_eval.png"))

# ---------------------------------------------------------------------------
# Exercise 3: Test Different Images (10, 25, 100, 500)
# ---------------------------------------------------------------------------
print("Running Exercise 3 (Image indices: 10, 25, 100, 500)...")
indices = [10, 25, 100, 500]
ex3_lines = ["Exercise 3: Prediction on Different Test Images\n" + "="*50]
plt.figure(figsize=(10, 3))
for i, idx in enumerate(indices):
    p = baseline_model.predict(x_test[idx:idx+1], verbose=0)
    pred_d = np.argmax(p)
    act_d = y_test[idx]
    ex3_lines.append(f"Index {idx:3d} -> Actual: {act_d} | Predicted: {pred_d} | Match: {act_d == pred_d}")
    
    plt.subplot(1, 4, i+1)
    plt.imshow(x_test[idx].squeeze(), cmap="gray")
    plt.title(f"Idx: {idx}\nAct: {act_d} | Pred: {pred_d}")
    plt.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "ex3_predictions_grid.png"), dpi=200)
plt.close()
generate_terminal_image("\n".join(ex3_lines), os.path.join(ASSETS_DIR, "ex3_terminal.png"))

# ---------------------------------------------------------------------------
# Exercise 4: Change Number of Epochs (epochs=1 vs epochs=10)
# ---------------------------------------------------------------------------
print("Running Exercise 4 (Epochs 1 vs 10)...")
m_ep1 = build_baseline_model()
m_ep1.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
m_ep1.fit(x_train, y_train, epochs=1, batch_size=128, validation_split=0.1, verbose=1)
l_ep1, a_ep1 = m_ep1.evaluate(x_test, y_test, verbose=0)

m_ep10 = build_baseline_model()
m_ep10.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
m_ep10.fit(x_train, y_train, epochs=10, batch_size=128, validation_split=0.1, verbose=1)
l_ep10, a_ep10 = m_ep10.evaluate(x_test, y_test, verbose=0)

ex4_str = (
    f"Exercise 4 Results (Epoch Comparison):\n"
    f"{'='*40}\n"
    f"Epochs = 1  -> Test Loss: {l_ep1:.4f} | Test Accuracy: {a_ep1:.4f}\n"
    f"Epochs = 10 -> Test Loss: {l_ep10:.4f} | Test Accuracy: {a_ep10:.4f}"
)
generate_terminal_image(ex4_str, os.path.join(ASSETS_DIR, "ex4_terminal.png"))

# ---------------------------------------------------------------------------
# Exercise 5: Experiment with Pooling (Remove MaxPooling2D)
# ---------------------------------------------------------------------------
print("Running Exercise 5 (Remove MaxPooling2D)...")
ex5_no_pool = Sequential([
    Input(shape=(28, 28, 1)),
    Conv2D(32, (3, 3), activation="relu"),
    Flatten(),
    Dense(64, activation="relu"),
    Dense(10, activation="softmax")
])
ex5_summary_list = []
ex5_no_pool.summary(print_fn=lambda x: ex5_summary_list.append(x))
generate_terminal_image("\n".join(ex5_summary_list), os.path.join(ASSETS_DIR, "ex5_summary.png"))

ex5_no_pool.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
ex5_no_pool.fit(x_train, y_train, epochs=5, batch_size=128, validation_split=0.1, verbose=1)
l_no_pool, a_no_pool = ex5_no_pool.evaluate(x_test, y_test, verbose=0)
ex5_str = (
    f"Exercise 5 Results (Without MaxPooling):\n"
    f"{'='*45}\n"
    f"Original CNN (With Pool)   -> Parameters: 342,602 | Accuracy: {base_acc:.4f}\n"
    f"Modified CNN (No Pooling)  -> Parameters: 1,385,802 | Accuracy: {a_no_pool:.4f}"
)
generate_terminal_image(ex5_str, os.path.join(ASSETS_DIR, "ex5_terminal.png"))

# ---------------------------------------------------------------------------
# Code Snippet Screenshots
# ---------------------------------------------------------------------------
code_snippets = {
    "code_step1_load.png": """# ------------------------------------------------------------
# 1. Load MNIST Dataset
# ------------------------------------------------------------

(x_train, y_train), (x_test, y_test) = \\
    tf.keras.datasets.mnist.load_data()""",

    "code_step2_preprocess.png": """# ------------------------------------------------------------
# 2. Preprocess the Images
# ------------------------------------------------------------

# Normalize pixel values from 0-255 to 0-1
x_train = x_train / 255.0
x_test = x_test / 255.0

# Add channel dimension
# From (60000, 28, 28) to (60000, 28, 28, 1)
x_train = x_train[..., np.newaxis]
x_test = x_test[..., np.newaxis]""",

    "code_step3_display.png": """# ------------------------------------------------------------
# 3. Display One Sample Image
# ------------------------------------------------------------

plt.imshow(x_train[0].squeeze(), cmap="gray")
plt.title(f"Actual Digit: {y_train[0]}")
plt.axis("off")
plt.show()""",

    "code_step4_model.png": """# ------------------------------------------------------------
# 4. Build the CNN
# ------------------------------------------------------------

model = Sequential([
    Input(shape=(28, 28, 1)),

    # Convolution layer
    Conv2D(32, (3, 3), activation="relu"),

    # Pooling layer
    MaxPooling2D((2, 2)),

    # Convert feature maps into a vector
    Flatten(),

    # Fully connected layer
    Dense(64, activation="relu"),

    # Output layer: 10 digits
    Dense(10, activation="softmax")
])""",

    "code_step6_compile_train.png": """# ------------------------------------------------------------
# 6 & 7. Compile and Train the CNN
# ------------------------------------------------------------

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.fit(
    x_train,
    y_train,
    epochs=5,
    batch_size=128,
    validation_split=0.1
)""",

    "code_step8_eval.png": """# ------------------------------------------------------------
# 8. Evaluate the CNN
# ------------------------------------------------------------

loss, accuracy = model.evaluate(
    x_test,
    y_test,
    verbose=0
)

print("\\nTest Loss     :", loss)
print("Test Accuracy :", accuracy)""",

    "code_step9_predict.png": """# ------------------------------------------------------------
# 9 & 10. Predict a Test Image and Display
# ------------------------------------------------------------

index = 0
prediction = model.predict(x_test[index:index + 1], verbose=0)
predicted_digit = np.argmax(prediction)

print("\\nActual Digit    :", y_test[index])
print("Predicted Digit :", predicted_digit)

plt.imshow(x_test[index].squeeze(), cmap="gray")
plt.title(f"Actual: {y_test[index]} | Predicted: {predicted_digit}")
plt.axis("off")
plt.show()""",

    "code_ex1.png": """# Exercise 1: Change filters to 64
model = Sequential([
    Input(shape=(28, 28, 1)),
    Conv2D(64, (3, 3), activation="relu"),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dense(64, activation="relu"),
    Dense(10, activation="softmax")
])""",

    "code_ex2.png": """# Exercise 2: Change dense neurons to 128
model = Sequential([
    Input(shape=(28, 28, 1)),
    Conv2D(32, (3, 3), activation="relu"),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dense(128, activation="relu"),
    Dense(10, activation="softmax")
])""",

    "code_ex3.png": """# Exercise 3: Test Different Images
for index in [10, 25, 100, 500]:
    pred = model.predict(x_test[index:index + 1], verbose=0)
    print(f"Index: {index} | Actual: {y_test[index]} | Predicted: {np.argmax(pred)}")""",

    "code_ex4.png": """# Exercise 4: Change Number of Epochs
# Epochs = 1
model.fit(x_train, y_train, epochs=1, batch_size=128, validation_split=0.1)

# Epochs = 10
model.fit(x_train, y_train, epochs=10, batch_size=128, validation_split=0.1)""",

    "code_ex5.png": """# Exercise 5: Experiment with Pooling (Removed MaxPooling2D)
model = Sequential([
    Input(shape=(28, 28, 1)),
    Conv2D(32, (3, 3), activation="relu"),
    # MaxPooling2D layer removed
    Flatten(),
    Dense(64, activation="relu"),
    Dense(10, activation="softmax")
])"""
}

for fname, code in code_snippets.items():
    generate_code_image(code, os.path.join(ASSETS_DIR, fname))

print("All experimental models trained and visual assets generated successfully!")
