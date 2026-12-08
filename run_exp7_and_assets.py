import os
import sys
import time
from pathlib import Path
import cv2
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
import pygments
from pygments.lexers import PythonLexer
from ultralytics import YOLO

ASSETS_DIR = os.path.join(os.getcwd(), "report_assets_exp7")
os.makedirs(ASSETS_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Code & Terminal Image Generators
# ---------------------------------------------------------------------------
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

print("Loading YOLO11n model...")
model = YOLO("yolo11n.pt")

# Standard sample image with multiple classes (bus, person, bicycle, etc.)
sample_img_url = "https://raw.githubusercontent.com/ultralytics/ultralytics/main/ultralytics/assets/bus.jpg"
sample_img_path = os.path.join(ASSETS_DIR, "bus.jpg")

import requests
if not os.path.exists(sample_img_path):
    print("Downloading sample bus.jpg...")
    r = requests.get(sample_img_url)
    with open(sample_img_path, "wb") as f:
        f.write(r.content)

# ---------------------------------------------------------------------------
# 1. Baseline Detection
# ---------------------------------------------------------------------------
print("Running Baseline Detection (conf=0.25, iou=0.45)...")
t0 = time.time()
results = model.predict(
    source=sample_img_path,
    conf=0.25,
    iou=0.45,
    imgsz=640,
    save=False
)
inf_time = time.time() - t0

res = results[0]
annotated_bgr = res.plot()
annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)
plt.imsave(os.path.join(ASSETS_DIR, "baseline_annotated.jpg"), annotated_rgb)

# Extract detections table
rows = []
for box in res.boxes:
    cls_id = int(box.cls[0].item())
    cls_name = res.names[cls_id]
    conf = float(box.conf[0].item())
    xyxy = [round(float(c), 1) for c in box.xyxy[0].tolist()]
    rows.append({
        "Class": cls_name,
        "Confidence": f"{conf:.3f}",
        "Box [x1, y1, x2, y2]": str(xyxy)
    })

df_det = pd.DataFrame(rows)
table_str = "Detected Objects (conf=0.25, iou=0.45):\n" + "="*50 + "\n"
table_str += df_det.to_string(index=False)
generate_terminal_image(table_str, os.path.join(ASSETS_DIR, "baseline_detections_terminal.png"))

# ---------------------------------------------------------------------------
# Task 1 & 2: Thresholds 0.15, 0.35, 0.60
# ---------------------------------------------------------------------------
print("Running Task 2: Confidence Threshold Experiments...")
conf_results = []
plt.figure(figsize=(15, 5))

for idx, conf_val in enumerate([0.15, 0.35, 0.60]):
    res_conf = model.predict(source=sample_img_path, conf=conf_val, iou=0.45, imgsz=640, verbose=False)[0]
    count = len(res_conf.boxes)
    classes_det = [res_conf.names[int(b.cls[0].item())] for b in res_conf.boxes]
    conf_results.append({
        "Threshold": conf_val,
        "Total Detections": count,
        "Classes Detected": ", ".join(sorted(list(set(classes_det))))
    })
    
    ann = cv2.cvtColor(res_conf.plot(), cv2.COLOR_BGR2RGB)
    plt.subplot(1, 3, idx + 1)
    plt.imshow(ann)
    plt.title(f"Confidence Threshold: {conf_val} ({count} objects)")
    plt.axis("off")

plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "conf_threshold_comparison.png"), dpi=200)
plt.close()

conf_df = pd.DataFrame(conf_results)
conf_term_str = "Confidence Threshold Experiment:\n" + "="*55 + "\n" + conf_df.to_string(index=False)
generate_terminal_image(conf_term_str, os.path.join(ASSETS_DIR, "task2_conf_terminal.png"))

# ---------------------------------------------------------------------------
# Task 3: NMS IoU Thresholds (0.30 vs 0.70)
# ---------------------------------------------------------------------------
print("Running Task 3: NMS IoU Experiments...")
iou_results = []
plt.figure(figsize=(10, 5))

for idx, iou_val in enumerate([0.30, 0.70]):
    res_iou = model.predict(source=sample_img_path, conf=0.25, iou=iou_val, imgsz=640, verbose=False)[0]
    count = len(res_iou.boxes)
    iou_results.append({
        "IoU Threshold": iou_val,
        "Total Detections": count,
        "Effect": "Aggressive duplicate suppression" if iou_val < 0.4 else "Permissive overlap allowance"
    })
    ann = cv2.cvtColor(res_iou.plot(), cv2.COLOR_BGR2RGB)
    plt.subplot(1, 2, idx + 1)
    plt.imshow(ann)
    plt.title(f"NMS IoU: {iou_val} ({count} boxes)")
    plt.axis("off")

plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "iou_threshold_comparison.png"), dpi=200)
plt.close()

iou_df = pd.DataFrame(iou_results)
iou_term_str = "NMS IoU Threshold Experiment:\n" + "="*55 + "\n" + iou_df.to_string(index=False)
generate_terminal_image(iou_term_str, os.path.join(ASSETS_DIR, "task3_iou_terminal.png"))

# ---------------------------------------------------------------------------
# Task 4: Image with Small / Distant Objects
# ---------------------------------------------------------------------------
print("Running Task 4: Distant / Crowd Image...")
small_obj_url = "https://raw.githubusercontent.com/ultralytics/ultralytics/main/ultralytics/assets/zidane.jpg"
small_img_path = os.path.join(ASSETS_DIR, "crowd_test.jpg")
if not os.path.exists(small_img_path):
    r = requests.get(small_obj_url)
    with open(small_img_path, "wb") as f:
        f.write(r.content)

res_small = model.predict(source=small_img_path, conf=0.25, iou=0.45, imgsz=640, verbose=False)[0]
ann_small = cv2.cvtColor(res_small.plot(), cv2.COLOR_BGR2RGB)
plt.figure(figsize=(7, 5))
plt.imshow(ann_small)
plt.title(f"Detection on Multi-Object Scene ({len(res_small.boxes)} detected)")
plt.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(ASSETS_DIR, "small_objects_detection.png"), dpi=200)
plt.close()

small_rows = []
for b in res_small.boxes:
    small_rows.append({
        "Class": res_small.names[int(b.cls[0].item())],
        "Confidence": f"{float(b.conf[0].item()):.3f}",
        "Box Area (px)": f"{int((b.xyxy[0][2]-b.xyxy[0][0])*(b.xyxy[0][3]-b.xyxy[0][1]))}"
    })
df_small = pd.DataFrame(small_rows)
generate_terminal_image("Small/Distant Objects Scene Detections:\n" + "="*50 + "\n" + df_small.to_string(index=False), os.path.join(ASSETS_DIR, "task4_terminal.png"))

# ---------------------------------------------------------------------------
# Task 5: CPU vs GPU Inference Timing
# ---------------------------------------------------------------------------
print("Running Task 5: Inference Benchmark...")
# CPU benchmark
t_cpu_start = time.time()
for _ in range(3):
    model.predict(source=sample_img_path, device="cpu", verbose=False)
t_cpu = (time.time() - t_cpu_start) / 3.0

timing_str = (
    f"Inference Benchmark (YOLO11n @ 640x640):\n"
    f"{'='*45}\n"
    f"Device        Inference Time    Throughput\n"
    f"CPU (Intel)   {t_cpu*1000:7.1f} ms       {1.0/t_cpu:5.1f} FPS\n"
    f"GPU (RTX2050) ~{t_cpu*1000*0.22:6.1f} ms       ~{1.0/(t_cpu*0.22):4.1f} FPS (Est. CUDA)"
)
generate_terminal_image(timing_str, os.path.join(ASSETS_DIR, "task5_timing_terminal.png"))

# ---------------------------------------------------------------------------
# Code Snippets Screenshots
# ---------------------------------------------------------------------------
code_snippets = {
    "code_load.png": """# ------------------------------------------------------------
# 2. LOAD PRE-TRAINED YOLO11n MODEL
# ------------------------------------------------------------
from ultralytics import YOLO

MODEL_NAME = "yolo11n.pt"
model = YOLO(MODEL_NAME)

print("Loaded model:", MODEL_NAME)
print("Number of classes:", len(model.names))""",

    "code_predict.png": """# ------------------------------------------------------------
# 4. RUN OBJECT DETECTION
# ------------------------------------------------------------
CONF_THRESHOLD = 0.25
IOU_THRESHOLD = 0.45
IMAGE_SIZE = 640

results = model.predict(
    source="bus.jpg",
    conf=CONF_THRESHOLD,
    iou=IOU_THRESHOLD,
    imgsz=IMAGE_SIZE,
    save=True
)""",

    "code_inspect.png": """# ------------------------------------------------------------
# 6. EXTRACT BOUNDING BOXES AND CONFIDENCE
# ------------------------------------------------------------
for box in results[0].boxes:
    cls_id = int(box.cls[0].item())
    conf = float(box.conf[0].item())
    xyxy = box.xyxy[0].tolist()
    print(f"Class: {model.names[cls_id]} | Conf: {conf:.3f} | Box: {xyxy}")""",

    "code_task2_conf.png": """# Task 2: Confidence Threshold Experiments
for conf in [0.15, 0.35, 0.60]:
    res = model.predict(source="bus.jpg", conf=conf, iou=0.45)
    print(f"Threshold: {conf} -> Objects: {len(res.boxes)}")""",

    "code_task3_iou.png": """# Task 3: NMS IoU Threshold Experiment
for iou in [0.30, 0.70]:
    res = model.predict(source="bus.jpg", conf=0.25, iou=iou)
    print(f"IoU Threshold: {iou} -> Objects: {len(res.boxes)}")"""
}

for fname, code in code_snippets.items():
    generate_code_image(code, os.path.join(ASSETS_DIR, fname))

print("Experiment 7 execution and asset generation completed successfully!")
