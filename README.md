# 🧠 Deep Learning Lab

Experiments built with **TensorFlow / Keras** — from classical MLPs to CNNs, data augmentation, object detection, and transfer learning.

[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)](https://python.org)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-ff6f00?logo=tensorflow&logoColor=white)](https://tensorflow.org)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter&logoColor=white)](https://jupyter.org)

---

## 📂 Projects

Each notebook in [`Projects/`](Projects/) is a self-contained deep learning experiment.

| # | Experiment | Dataset | Model | Notebook |
|---|------------|---------|-------|----------|
| 1 | Iris MLP — Architecture & Epochs | Iris | MLP | [`exp_1.ipynb`](Projects/exp_1.ipynb) |
| 2 | Wine MLP — Activations & Optimizers | Wine | MLP | [`exp_2.ipynb`](Projects/exp_2.ipynb) |
| 3 | Iris MLP — Neurons & Depth | Iris | MLP | [`exp_3.ipynb`](Projects/exp_3.ipynb) |
| 4 | Wine MLP — Regularization Deep Dive | Wine | MLP | [`exp_4.ipynb`](Projects/exp_4.ipynb) |
| 5 | MNIST CNN from Scratch | MNIST | CNN | [`exp_5.ipynb`](Projects/exp_5.ipynb) |
| 6 | MNIST CNN + Data Augmentation | MNIST | CNN | [`exp_6.ipynb`](Projects/exp_6.ipynb) |
| 7 | YOLO11n Object Detection | COCO (pre-trained) | YOLO11n | [`DL_Exp. 7.ipynb`](Projects/DL_Exp.%207.ipynb) |
| 8 | MobileNetV2 Transfer Learning | Intel Image Classification | MobileNetV2 | [`Exp_8.ipynb`](Projects/Exp_8.ipynb) |

### Experiment 1 — Iris Classification MLP
Build a multi-layer perceptron on the Iris dataset. Covers dataset exploration, train/test split, a single-hidden-layer MLP, modification to two hidden layers, epoch experiments (10 → 30 → 50), prediction, and training-accuracy visualization.

- **Dataset:** Iris (150 samples, 4 features, 3 classes)
- **Techniques:** Sequential MLP, ReLU, softmax, Adam optimizer, `sparse_categorical_crossentropy`

### Experiment 2 — Wine Classification MLP
Train an MLP on the Wine dataset with feature scaling and one-hot encoding. Compares activation functions (ReLU, tanh, sigmoid) and optimizers (SGD, Adam, RMSprop), including combined sweeps.

- **Dataset:** Wine (178 samples, 13 features, 3 classes)
- **Techniques:** `StandardScaler`, `to_categorical`, stratified split, activation sweep, optimizer sweep

### Experiment 3 — Iris MLP: Neurons & Depth
Studies how network capacity affects Iris classification. Compares a wider hidden layer (32 vs 16 neurons) against a deeper stack of four hidden layers.

- **Dataset:** Iris (150 samples, 4 features, 3 classes)
- **Techniques:** neuron-count experiment, depth experiment, training curves

### Experiment 4 — Wine MLP: Regularization Deep Dive
A comprehensive lab extending Experiment 2. Covers preprocessing, scaling, learning-rate, batch-size, and epoch sweeps, plus dropout, batch normalization, early stopping, L2 regularization, and combined regularization with generalization-gap analysis.

- **Dataset:** Wine (178 samples, 13 features, 3 classes)
- **Techniques:** scaling, LR/batch/epoch sweeps, Dropout, BatchNormalization, EarlyStopping, L2 regularization, combined regularization

### Experiment 5 — MNIST CNN from Scratch
A simple convolutional neural network for handwritten-digit classification. Builds a Conv2D → MaxPool → Flatten → Dense stack, trains, evaluates, and predicts a single test image.

- **Dataset:** MNIST (60k train / 10k test, 28×28 grayscale, 10 classes)
- **Techniques:** `Conv2D`, `MaxPooling2D`, `Flatten`, softmax

### Experiment 6 — MNIST CNN + Data Augmentation
Trains the same CNN with and without Keras data-augmentation layers (`RandomRotation`, `RandomTranslation`, `RandomZoom`) and compares training/validation accuracy, loss, and generalization gap.

- **Dataset:** MNIST
- **Techniques:** data augmentation, overfitting comparison, accuracy/loss curves

### Experiment 7 — YOLO11n Object Detection
Runs inference with a pre-trained YOLO11n (nano) COCO model. Detects objects, draws bounding boxes with class labels and confidence scores, runs a confidence-threshold experiment, and exports results to CSV/ZIP.

- **Dataset:** COCO classes (pre-trained); supports your own images
- **Techniques:** Ultralytics YOLO, confidence/IoU thresholds, non-maximum suppression
- **Weights:** [`Projects/yolo11n.pt`](Projects/yolo11n.pt)

### Experiment 8 — MobileNetV2 Transfer Learning
Compares a CNN trained from scratch against MobileNetV2 (ImageNet pre-trained) on the Intel Image Classification dataset. Includes feature extraction, fine-tuning the last 30 layers, accuracy/loss curves, confusion matrices, and a metrics table.

- **Dataset:** Intel Image Classification (6 classes: buildings, forest, glacier, mountain, sea, street)
- **Techniques:** MobileNetV2, feature extraction, fine-tuning, data augmentation, classification report

---

## 📊 Datasets

The [`datasets/`](datasets/) folder holds image data used by the experiments.

| Dataset | Task | Classes | Used in |
|---------|------|---------|---------|
| Iris | Classification | 3 | Exp 1, Exp 3 |
| Wine | Classification | 3 | Exp 2, Exp 4 |
| MNIST | Digit classification | 10 | Exp 5, Exp 6 |
| COCO (pre-trained) | Object detection | 80 | Exp 7 |
| Intel Image Classification | Scene classification | 6 | Exp 8 |

> **Note:** `datasets/` is gitignored (see `.gitignore`). Download the Intel Image Classification ZIP and extract it to `datasets/IntelClassification` before running Experiment 8.

---

## 🚀 How to Run

```bash
pip install tensorflow numpy pandas matplotlib scikit-learn ultralytics opencv-python pillow
```

Open any `.ipynb` in **Jupyter Notebook**, **JupyterLab**, **VS Code**, or **Google Colab** and run the cells top to bottom.

- Exp 8 expects `datasets/IntelClassification` with `train`, `val`, and `test` class folders.
- Exp 7 works on CPU, but a GPU (T4 recommended) is faster.
