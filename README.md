<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Deep Learning Lab — Experiments</title>
<style>
  :root{
    --bg:#0b1021;
    --card:#121a2e;
    --card-hover:#172440;
    --accent:#7c4dff;
    --accent-soft:rgba(124,77,255,0.15);
    --text:#e8eaf6;
    --muted:#94a3b8;
    --border:#1f2a44;
    --green:#22c55e;
    --blue:#3b82f6;
    --purple:#a855f7;
    --orange:#fb923c;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  body{
    font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif,"Apple Color Emoji","Segoe UI Emoji";
    background:var(--bg);
    color:var(--text);
    line-height:1.6;
    padding:40px 20px;
    max-width:1100px;
    margin:0 auto;
  }
  .header{text-align:center;padding:60px 20px 40px;border-bottom:1px solid var(--border);margin-bottom:40px}
  .header h1{font-size:2.6rem;font-weight:800;letter-spacing:-0.5px;margin-bottom:10px;background:linear-gradient(90deg,#7c4dff,#3b82f6);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
  .header p.sub{color:var(--muted);font-size:1.1rem;margin-bottom:20px}
  .badges{display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin-top:18px}
  .badge{
    display:inline-flex;align-items:center;gap:6px;
    padding:6px 14px;border-radius:999px;background:var(--card);border:1px solid var(--border);
    color:var(--muted);font-size:0.82rem;font-weight:600;
  }
  .badge b{color:var(--text)}
  .toc{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:24px 30px;margin-bottom:40px}
  .toc h2{font-size:1.25rem;margin-bottom:14px;color:var(--accent)}
  .toc ol{list-style:inside decimal;padding-left:18px;color:var(--muted)}
  .toc li{margin:6px 0}
  .toc a{color:var(--text);text-decoration:none}
  .toc a:hover{color:var(--accent)}
  .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px;margin-bottom:50px}
  .card{
    background:var(--card);border:1px solid var(--border);border-radius:20px;padding:26px;position:relative;
    transition:transform .2s,border-color .2s,box-shadow .2s;
  }
  .card:hover{border-color:var(--accent);box-shadow:0 12px 30px rgba(0,0,0,0.35);transform:translateY(-4px)}
  .card.kill{background:linear-gradient(135deg,#121a2e,#0e1630)}
  .chip{display:inline-block;padding:3px 10px;border-radius:999px;font-size:0.72rem;font-weight:700;text-transform:uppercase;letter-spacing:.4px;margin-right:6px}
  .chip.nn{background:var(--accent-soft);color:#b39bf2;border:1px solid rgba(124,77,255,0.35)}
  .chip.cnn{background:rgba(59,130,246,0.15);color:#93c5fd;border:1px solid rgba(59,130,246,0.35)}
  .chip.yolo{background:rgba(168,85,247,0.15);color:#d8b4fe;border:1px solid rgba(168,85,247,0.35)}
  .chip.tl{background:rgba(251,146,60,0.15);color:#fdba74;border:1px solid rgba(251,146,60,0.35)}
  .card h3{font-size:1.2rem;margin-bottom:10px;font-weight:700}
  .card p{color:var(--muted);font-size:0.92rem;margin-bottom:16px}
  .card .meta{margin-top:18px;padding-top:14px;border-top:1px solid var(--border);font-size:0.84rem;color:var(--muted)}
  .card .meta span{display:block;margin:4px 0}
  .card a.file{color:var(--accent);font-weight:700;text-decoration:none}
  .card a.file:hover{text-decoration:underline}
  .section{margin-bottom:56px}
  .section h2{font-size:1.5rem;margin-bottom:18px;display:flex;align-items:center;gap:10px}
  .section h2 .num{width:30px;height:30px;border-radius:50%;background:var(--accent);color:#000;display:inline-flex;align-items:center;justify-content:center;font-weight:800;font-size:0.9rem}
  table{width:100%;border-collapse:collapse;margin:18px 0;background:var(--card);border:1px solid var(--border);border-radius:14px;overflow:hidden;font-size:0.88rem}
  th,td{padding:12px 16px;text-align:left;border-bottom:1px solid var(--border)}
  th{background:#0e1630;color:var(--accent);font-weight:700;text-transform:uppercase;font-size:0.75rem;letter-spacing:.4px}
  tr:last-child td{border-bottom:none}
  tr:hover td{background:rgba(124,77,255,0.06)}
  .highlight{background:var(--card);border-left:4px solid var(--accent);padding:16px 20px;border-radius:0 10px 10px 0;margin:20px 0;color:var(--text)}
  .highlight b{color:var(--accent)}
  .note{color:var(--muted);font-size:0.88rem;margin-top:8px}
  code{background:#161d30;padding:2px 8px;border-radius:6px;font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:0.86rem;color:#a5b4fc}
  .footer{border-top:1px solid var(--border);padding-top:30px;color:var(--muted);font-size:0.86rem;text-align:center}
  .footer a{color:var(--accent);text-decoration:none}
  details{background:var(--card);border:1px solid var(--border);border-radius:12px;margin:14px 0;overflow:hidden}
  summary{padding:14px 18px;cursor:pointer;font-weight:700;list-style:none;background:rgba(255,255,255,0.02)}
  details[open] summary{border-bottom:1px solid var(--border);border-radius:12px 12px 0 0;margin-bottom:0}
  .details-body{padding:16px 18px;color:var(--muted);font-size:0.92rem}
  .details-body ul{margin:8px 0 0 20px}
  .details-body li{margin:4px 0}
  .twocol{display:grid;grid-template-columns:1fr 1fr;gap:26px}
  @media(max-width:768px){.twocol{grid-template-columns:1fr}body{padding:20px 16px}}
</style>
</head>
<body>

<div class="header">
  <h1>Deep Learning Lab</h1>
  <p class="sub">End-to-end deep learning experiments &mdash; from classical MLPs to CNNs, data augmentation, object detection, and transfer learning.</p>
  <div class="badges">
    <span class="badge">Framework: <b>TensorFlow / Keras</b></span>
    <span class="badge">Language: <b>Python 3</b></span>
    <span class="badge">Notebooks: <b>8 experiments</b></span>
    <span class="badge">Models: <b>MLP &bull; CNN &bull; YOLO11n &bull; MobileNetV2</b></span>
  </div>
</div>

<div class="toc">
  <h2>&#128214; Experiments at a glance</h2>
  <ol>
    <li><a href="#project-1">Exp 1 &mdash; Iris MLP: Architecture &amp; Epochs</a></li>
    <li><a href="#project-2">Exp 2 &mdash; Wine MLP: Activations &amp; Optimizers</a></li>
    <li><a href="#project-3">Exp 3 &mdash; Iris MLP: Neurons &amp; Hidden Layers</a></li>
    <li><a href="#project-4">Exp 4 &mdash; Wine MLP: Regularization Deep Dive</a></li>
    <li><a href="#project-5">Exp 5 &mdash; MNIST CNN from Scratch</a></li>
    <li><a href="#project-6">Exp 6 &mdash; MNIST CNN + Data Augmentation</a></li>
    <li><a href="#project-7">Exp 7 &mdash; YOLO11n Object Detection</a></li>
    <li><a href="#project-8">Exp 8 &mdash; MobileNetV2 Transfer Learning</a></li>
  </ol>
</div>

<div class="grid" id="projects">
  <!-- Project 1 -->
  <div class="card">
    <span class="chip nn">MLP</span>
    <h3>Experiment 1 &mdash; Iris Classification MLP</h3>
    <p>Build a multi-layer perceptron on the Iris dataset. Explores dataset structure, hidden-layer count, training epochs, prediction, and accuracy visualization.</p>
    <div class="meta">
      <span>&#128209; Dataset: Iris (150 samples, 4 features, 3 classes)</span>
      <span>&#128187; Techniques: train/test split, Sequential MLP, ReLU, softmax, Adam, accuracy plots</span>
      <span>&#128421; File: <a class="file" href="Projects/exp_1.ipynb">exp_1.ipynb</a></span>
    </div>
  </div>
  <!-- Project 2 -->
  <div class="card">
    <span class="chip nn">MLP</span>
    <h3>Experiment 2 &mdash; Wine Classification MLP</h3>
    <p>Train an MLP on the Wine dataset with feature scaling and one-hot encoding. Compares activation functions (ReLU, tanh, sigmoid) and optimizers (SGD, Adam, RMSprop), including combined sweeps.</p>
    <div class="meta">
      <span>&#128209; Dataset: Wine (178 samples, 13 features, 3 classes)</span>
      <span>&#128187; Techniques: StandardScaler, to_categorical, activation sweep, optimizer sweep</span>
      <span>&#128421; File: <a class="file" href="Projects/exp_2.ipynb">exp_2.ipynb</a></span>
    </div>
  </div>
  <!-- Project 3 -->
  <div class="card">
    <span class="chip nn">MLP</span>
    <h3>Experiment 3 &mdash; Iris MLP: Neurons &amp; Depth</h3>
    <p>Studies how network capacity affects Iris classification. Compares a wider hidden layer (32 vs 16 neurons) against a deeper stack of four hidden layers.</p>
    <div class="meta">
      <span>&#128209; Dataset: Iris (150 samples, 4 features, 3 classes)</span>
      <span>&#128187; Techniques: neuron count experiment, depth experiment, training curves</span>
      <span>&#128421; File: <a class="file" href="Projects/exp_3.ipynb">exp_3.ipynb</a></span>
    </div>
  </div>
  <!-- Project 4 -->
  <div class="card kill">
    <span class="chip nn">MLP</span>
    <h3>Experiment 4 &mdash; Wine MLP: Regularization Deep Dive</h3>
    <p>A comprehensive lab extending Exp 2. Covers preprocessing, scaling, learning-rate, batch-size, and epoch sweeps, plus dropout, batch normalization, early stopping, L2 regularization, and combined regularization with generalization-gap analysis.</p>
    <div class="meta">
      <span>&#128209; Dataset: Wine (178 samples, 13 features, 3 classes)</span>
      <span>&#128187; Techniques: scaling, LR/batch/epoch sweeps, Dropout, BatchNorm, EarlyStopping, L2, combined regularization</span>
      <span>&#128421; File: <a class="file" href="Projects/exp_4.ipynb">exp_4.ipynb</a></span>
      <span>&#128204; Report: <a class="file" href="LAB_Report_files/Experiment 4-5 Lab Report.docx">Lab Report (docx)</a></span>
    </div>
  </div>
  <!-- Project 5 -->
  <div class="card">
    <span class="chip cnn">CNN</span>
    <h3>Experiment 5 &mdash; MNIST CNN from Scratch</h3>
    <p>A simple convolutional neural network for handwritten-digit classification. Loads MNIST, normalizes pixels, builds a Conv2D &rarr; MaxPool &rarr; Flatten &rarr; Dense stack, trains, and evaluates.</p>
    <div class="meta">
      <span>&#128209; Dataset: MNIST (60k train / 10k test, 28&times;28 grayscale, 10 classes)</span>
      <span>&#128187; Techniques: Conv2D, MaxPooling2D, Flatten, softmax, training/evaluation, single-image prediction</span>
      <span>&#128421; File: <a class="file" href="Projects/exp_5.ipynb">exp_5.ipynb</a></span>
      <span>&#128204; Report: <a class="file" href="LAB_Report_files/Experiment_5_Lab_Report.docx">Lab Report (docx)</a></span>
    </div>
  </div>
  <!-- Project 6 -->
  <div class="card">
    <span class="chip cnn">CNN</span>
    <span class="chip" style="background:rgba(168,85,247,0.15);color:#d8b4fe;border:1px solid rgba(168,85,247,0.35)">Augmentation</span>
    <h3>Experiment 6 &mdash; MNIST CNN + Data Augmentation</h3>
    <p>Trains the same CNN with and without Keras data-augmentation layers (RandomRotation, RandomTranslation, RandomZoom) and compares training/validation accuracy, loss, and generalization gap.</p>
    <div class="meta">
      <span>&#128209; Dataset: MNIST</span>
      <span>&#128187; Techniques: RandomRotation, RandomTranslation, RandomZoom, overfitting comparison</span>
      <span>&#128421; File: <a class="file" href="Projects/exp_6.ipynb">exp_6.ipynb</a></span>
    </div>
  </div>
  <!-- Project 7 -->
  <div class="card">
    <span class="chip yolo">YOLO</span>
    <h3>Experiment 7 &mdash; YOLO11n Object Detection</h3>
    <p>Runs inference with a pre-trained YOLO11n (nano) COCO model. Detects objects, draws bounding boxes with class labels and confidence scores, runs a confidence-threshold experiment, and exports results to CSV/ZIP.</p>
    <div class="meta">
      <span>&#128209; Dataset: COCO classes (pre-trained), your own images supported</span>
      <span>&#128187; Techniques: Ultralytics YOLO, conf/IoU thresholds, NMS, annotated output images</span>
      <span>&#128421; File: <a class="file" href="Projects/DL_Exp. 7.ipynb">DL_Exp. 7.ipynb</a></span>
      <span>&#128218; Weights: <a class="file" href="Projects/yolo11n.pt">yolo11n.pt</a></span>
      <span>&#128204; Report: <a class="file" href="LAB_Report_files/Experiment_7_Lab_Report.docx">Lab Report (docx)</a></span>
    </div>
  </div>
  <!-- Project 8 -->
  <div class="card">
    <span class="chip tl">Transfer Learning</span>
    <span class="chip cnn">CNN</span>
    <h3>Experiment 8 &mdash; MobileNetV2 Transfer Learning</h3>
    <p>Compares a CNN trained from scratch against MobileNetV2 (ImageNet pre-trained) on the Intel Image Classification dataset. Includes feature extraction, fine-tuning the last 30 layers, accuracy/loss curves, confusion matrices, and a metrics table.</p>
    <div class="meta">
      <span>&#128209; Dataset: Intel Image Classification (6 classes: buildings, forest, glacier, mountain, sea, street)</span>
      <span>&#128187; Techniques: MobileNetV2, feature extraction, fine-tuning, data augmentation, classification report</span>
      <span>&#128421; File: <a class="file" href="Projects/Exp_8.ipynb">Exp_8.ipynb</a></span>
      <span>&#128466; Data: <a class="file" href="datasets/IntelClassification">datasets/IntelClassification</a></span>
    </div>
  </div>
</div>

<div class="section" id="how-to-run">
  <h2><span class="num">1</span>How to Run</h2>
  <div class="twocol">
    <div>
      <h3>Prerequisites</h3>
      <p>Python 3.8+ with TensorFlow/Keras installed. Experiment 7 additionally needs <code>ultralytics</code>, <code>opencv-python</code>, and <code>pillow</code>.</p>
      <div class="highlight">
        <b>Quick install:</b><br>
        <code>pip install tensorflow numpy pandas matplotlib scikit-learn ultralytics opencv-python pillow</code>
      </div>
    </div>
    <div>
      <h3>Run a notebook</h3>
      <p>Open any <code>.ipynb</file> in <b>Jupyter Notebook</b>, <b>JupyterLab</b>, <b>VS Code</b>, or <b>Google Colab</b> and run the cells top to bottom.</p>
      <p class="note">Exp 8 expects <code>datasets/IntelClassification</code> with <code>train</code>, <code>val</code>, and <code>test</code> class folders. Exp 7 works on CPU but a GPU (T4 recommended) is faster.</p>
    </div>
  </div>
</div>

<div class="section" id="datasets">
  <h2><span class="num">2</span>Datasets Used</h2>
  <table>
    <thead><tr><th>Dataset</th><th>Task</th><th>Samples</th><th>Classes</th><th>Used in</th></tr></thead>
    <tbody>
      <tr><td>Iris</td><td>Classification</td><td>150</td><td>3</td><td>Exp 1, Exp 3</td></tr>
      <tr><td>Wine</td><td>Classification</td><td>178</td><td>3</td><td>Exp 2, Exp 4</td></tr>
      <tr><td>MNIST</td><td>Digit classification</td><td>70,000</td><td>10</td><td>Exp 5, Exp 6</td></tr>
      <tr><td>COCO (pre-trained)</td><td>Object detection</td><td>&mdash;</td><td>80</td><td>Exp 7</td></tr>
      <tr><td>Intel Image Classification</td><td>Scene classification</td><td>&mdash;</td><td>6</td><td>Exp 8</td></tr>
    </tbody>
  </table>
</div>

<div class="section" id="lab-reports">
  <h2><span class="num">3</span>Lab Reports</h2>
  <table>
    <thead><tr><th>Experiment</th><th>Report File</th></tr></thead>
    <tbody>
      <tr><td>Experiments 4 &amp; 5</td><td><a href="LAB_Report_files/Experiment 4-5 Lab Report.docx">Experiment 4-5 Lab Report.docx</a></td></tr>
      <tr><td>Experiment 5</td><td><a href="LAB_Report_files/Experiment_5_Lab_Report.docx">Experiment_5_Lab_Report.docx</a></td></tr>
      <tr><td>Experiment 7</td><td><a href="LAB_Report_files/Experiment_7_Lab_Report.docx">Experiment_7_Lab_Report.docx</a></td></tr>
    </tbody>
  </table>
</div>

<div class="section" id="theory">
  <h2><span class="num">4</span>Theory &amp; Course Material</h2>
  <p>The <code>Theory/</code> folder contains the course syllabus, unit notes, assignments, practice sets, and backpropagation/SVD numericals supporting these experiments.</p>
  <details>
    <summary>Browse theory materials</summary>
    <div class="details-body">
      <ul>
        <li>DL Syllabus.pdf</li>
        <li>Unit 1 &bull; Unit 2 &bull; Unit 3 &bull; Unit 4 &bull; Unit 5</li>
        <li>Assignment 1 &bull; Assignment 2 &bull; Practice Set A</li>
        <li>BP Numerical.pdf &bull; SVD.pdf</li>
      </ul>
    </div>
  </details>
</div>

<div class="section" id="repo-structure">
  <h2><span class="num">5</span>Repository Structure</h2>
  <pre style="background:#0e1630;padding:18px 22px;border-radius:12px;border:1px solid var(--border);font-size:0.85rem;overflow:auto;color:#cbd5e1">
deep_learning/
├── Projects/                 # All experiment notebooks
│   ├── exp_1.ipynb           # Iris MLP (architecture &amp; epochs)
│   ├── exp_2.ipynb           # Wine MLP (activations &amp; optimizers)
│   ├── exp_3.ipynb           # Iris MLP (neurons &amp; depth)
│   ├── exp_4.ipynb           # Wine MLP (regularization deep dive)
│   ├── exp_5.ipynb           # MNIST CNN from scratch
│   ├── exp_6.ipynb           # MNIST CNN + data augmentation
│   ├── DL_Exp. 7.ipynb       # YOLO11n object detection
│   ├── Exp_8.ipynb           # MobileNetV2 transfer learning
│   └── yolo11n.pt            # Pre-trained YOLO11n weights
├── datasets/                 # Intel Image Classification data (gitignored)
├── LAB_Report_files/         # Experiment lab reports (.docx)
├── Theory/                   # Syllabus, units, assignments, numericals
└── README.md
  </pre>
</div>

<div class="footer">
  Deep Learning Lab &middot; Experiments 1&ndash;8 &middot; Built with TensorFlow/Keras.
  <br><a href="#projects">Back to projects &#8593;</a>
</div>

</body>
</html>
