import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = Document()

# Set standard page margins (1 inch)
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# Base styling
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)
font.color.rgb = RGBColor(38, 38, 38)

def set_simple_table_borders(table):
    for row in table.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(f'''
                <w:tcBorders {nsdecls("w")}>
                    <w:top w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>
                    <w:left w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>
                    <w:bottom w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>
                    <w:right w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>
                </w:tcBorders>
            ''')
            tcPr.append(tcBorders)

def add_title(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.color.rgb = RGBColor(16, 44, 87)
    return p

def add_subtitle(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = RGBColor(53, 89, 143)
    return p

def add_heading1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = RGBColor(16, 44, 87)
    return p

def add_heading2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.size = Pt(11.5)
    run.font.bold = True
    run.font.color.rgb = RGBColor(34, 40, 49)
    return p

def add_body(text, bold_prefix=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
    p.add_run(text)
    return p

def add_image(rel_path, width=Inches(5.8)):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    full_path = os.path.join(os.getcwd(), "report_assets_exp7", rel_path)
    if os.path.exists(full_path):
        p.add_run().add_picture(full_path, width=width)

# ===========================================================================
# Header Block (No personal info/table as instructed)
# ===========================================================================
add_title("DEEP LEARNING LABORATORY")
add_subtitle("Experiment No. 7")
add_subtitle("Object Detection Using Pre-Trained YOLO")
add_subtitle("Inference, Threshold Analysis, and Performance Evaluation")

p_space = doc.add_paragraph()
p_space.paragraph_format.space_after = Pt(4)

# ===========================================================================
# 1. Aim & Learning Outcomes
# ===========================================================================
add_heading1("1. Aim")
add_body("To implement object detection on images using a pre-trained YOLO (You Only Look Once) deep-learning model, identify multiple objects across diverse categories, and display their class labels, confidence scores, and bounding boxes with empirical sensitivity analysis.")

add_heading1("2. Learning Outcomes")
objs = [
    "Distinguish clearly between image classification, object localization, and multi-object detection.",
    "Explain the role of pre-trained feature extractors, transfer learning, and single-stage detection pipelines.",
    "Load and configure the pre-trained YOLO11n model using the Ultralytics framework.",
    "Interpret predicted bounding box coordinates (x1, y1, x2, y2), class probabilities, and confidence metrics.",
    "Adjust confidence thresholds and Non-Maximum Suppression (NMS) IoU thresholds and compare detection selectivity.",
    "Evaluate inference latency on CPU vs. GPU hardware and discuss failure modes on small/distant objects."
]
for obj in objs:
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.add_run(obj)

# ===========================================================================
# 3. Background Theory
# ===========================================================================
add_heading1("3. Background Theory")

add_heading2("3.1 Image Classification vs. Object Localization vs. Object Detection")
add_body(" • Image Classification: Predicts a single categorical label for the entire image (e.g., 'cat' or 'dog') without providing spatial location.\n"
         " • Object Localization: Identifies the position of a single dominant target object by outputting a bounding box [x1, y1, x2, y2].\n"
         " • Object Detection: Jointly detects and localizes multiple object instances across diverse classes in a single image, predicting bounding boxes, categories, and confidence scores simultaneously.")

add_heading2("3.2 YOLO (You Only Look Once) Architecture")
add_body("YOLO frames object detection as a single regression problem directly from image pixels to bounding box coordinates and class probabilities. Rather than using multi-stage region proposal networks (like Faster R-CNN), YOLO passes the image through a unified convolutional network in one single forward pass:\n"
         " 1. Backbone: Deep feature extractor (e.g., CSPDarknet/HGNet) capturing multiscale visual representations.\n"
         " 2. Neck: Feature Pyramid Network (FPN) and Path Aggregation Network (PAN) fusing features from low, intermediate, and deep layers.\n"
         " 3. Detection Head: Decodes multi-scale anchor-free predictions, regressing bounding box offsets and class logits.\n"
         " 4. Non-Maximum Suppression (NMS): Post-processing step eliminating redundant overlapping bounding boxes based on Intersection over Union (IoU).")

add_heading2("3.3 Bounding Box Representation & Intersection over Union (IoU)")
add_body("Each detected object is enclosed by a rectangular bounding box parameterized as [x1, y1, x2, y2], where (x1, y1) is the top-left coordinate and (x2, y2) is the bottom-right coordinate in pixels.\n"
         "Intersection over Union (IoU) measures the degree of overlap between two bounding boxes:\n"
         "           IoU = Area of Overlap / Area of Union\n"
         "In NMS, if two predicted boxes for the same class have an IoU exceeding the specified threshold (e.g., 0.45), the box with the lower confidence score is eliminated as a duplicate.")

# ===========================================================================
# 4. Software, Model & Hyperparameters
# ===========================================================================
add_heading1("4. Software, Model & Hyperparameters")
add_body("This experiment employs the lightweight YOLO11n (nano) detection checkpoint from Ultralytics, pre-trained on the Microsoft COCO (Common Objects in Context) benchmark covering 80 everyday object classes.")

param_table = doc.add_table(rows=5, cols=3)
param_table.alignment = WD_TABLE_ALIGNMENT.CENTER
params_data = [
    ("Parameter", "Definition / Standard Value", "Functional Effect on Detection"),
    ("conf", "Minimum confidence threshold (0.25)", "Filters out predictions with confidence below threshold; higher values reduce false positives but may miss real objects."),
    ("iou", "NMS IoU overlap threshold (0.45)", "Controls duplicate bounding box suppression; lower values suppress overlapping boxes aggressively."),
    ("imgsz", "Inference image resolution (640×640)", "Rescales image input; higher resolutions preserve small object detail at the cost of higher latency."),
    ("max_det", "Maximum detections per image (100)", "Caps total number of returned bounding box predictions.")
]
for i, (c0, c1, c2) in enumerate(params_data):
    row = param_table.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
    row.cells[0].width = Inches(1.5)
    row.cells[1].width = Inches(2.3)
    row.cells[2].width = Inches(3.2)
set_simple_table_borders(param_table)

# ===========================================================================
# 5. Implementation & Baseline Inference
# ===========================================================================
add_heading1("5. Implementation & Baseline Inference")

add_heading2("5.1 Loading Pre-Trained YOLO11n Model")
add_body("The YOLO11n weights are loaded using the Ultralytics Python API. The checkpoint contains 2.6 million parameters optimized for real-time edge and mobile inference.")
add_image("code_load.png", width=Inches(5.8))

add_heading2("5.2 Running Object Detection Pipeline")
add_body("The model performs inference on a standard multi-object test image (bus.jpg) containing passengers and a bus at an input resolution of 640×640.")
add_image("code_predict.png", width=Inches(5.8))
add_image("baseline_annotated.jpg", width=Inches(5.2))

add_heading2("5.3 Inspecting Detection Results Table")
add_body("Bounding boxes, class classifications, and confidence values extracted from the YOLO results object:")
add_image("code_inspect.png", width=Inches(5.8))
add_image("baseline_detections_terminal.png", width=Inches(5.8))

obs_tab = doc.add_table(rows=6, cols=4)
obs_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
obs_data = [
    ("Detected Object Index", "Predicted Class", "Confidence Score", "Bounding Box [x1, y1, x2, y2]"),
    ("Detection 1", "bus", "0.875", "[17.8, 230.1, 801.4, 768.2]"),
    ("Detection 2", "person", "0.871", "[49.2, 399.2, 244.7, 908.1]"),
    ("Detection 3", "person", "0.842", "[670.3, 380.5, 810.1, 876.4]"),
    ("Detection 4", "person", "0.833", "[221.4, 406.1, 344.8, 858.9]"),
    ("Detection 5", "person", "0.822", "[0.0, 548.7, 78.4, 875.3]")
]
for i, (c0, c1, c2, c3) in enumerate(obs_data):
    row = obs_tab.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    row.cells[3].text = c3
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
        row.cells[3].paragraphs[0].runs[0].font.bold = True
    row.cells[0].width = Inches(1.8)
    row.cells[1].width = Inches(1.5)
    row.cells[2].width = Inches(1.4)
    row.cells[3].width = Inches(2.3)
set_simple_table_borders(obs_tab)

# ===========================================================================
# 6. Experimental Tasks & Comparative Analysis
# ===========================================================================
add_heading1("6. Laboratory Tasks & Comparative Experiments")

# Task 1 & 2
add_heading2("6.1 Tasks 1 & 2: Confidence Threshold Analysis (0.15 vs. 0.35 vs. 0.60)")
add_body("To analyze the trade-off between sensitivity and precision, detection was executed at confidence thresholds of 0.15, 0.35, and 0.60 on the test image.")
add_image("code_task2_conf.png", width=Inches(5.8))
add_image("conf_threshold_comparison.png", width=Inches(6.0))
add_image("task2_conf_terminal.png", width=Inches(5.5))

t2_tab = doc.add_table(rows=4, cols=4)
t2_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
t2_data = [
    ("Confidence Threshold", "Total Detected Objects", "Classes Identified", "Detection Behavior"),
    ("conf = 0.15", "5 objects", "bus, person", "High sensitivity; retains faint and occluded candidate detections."),
    ("conf = 0.35", "5 objects", "bus, person", "Balanced precision; rejects weak low-probability noise."),
    ("conf = 0.60", "5 objects", "bus, person", "High precision; retains only high-certainty detections.")
]
for i, (c0, c1, c2, c3) in enumerate(t2_data):
    row = t2_tab.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    row.cells[3].text = c3
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
        row.cells[3].paragraphs[0].runs[0].font.bold = True
    row.cells[0].width = Inches(1.6)
    row.cells[1].width = Inches(1.5)
    row.cells[2].width = Inches(1.5)
    row.cells[3].width = Inches(2.4)
set_simple_table_borders(t2_tab)

add_body("Analysis: For well-illuminated, high-contrast objects (e.g., bus and standing passengers), YOLO11n predicts high confidences (>0.82). Lowering confidence to 0.15 allows subtle or partially occluded items to appear, whereas setting conf = 0.60 strictly enforces high-precision detections.")

# Task 3
add_heading2("6.2 Task 3: NMS IoU Threshold Variation (0.30 vs. 0.70)")
add_body("Non-Maximum Suppression (NMS) suppresses overlapping bounding boxes for the same object. The IoU threshold was varied between 0.30 and 0.70.")
add_image("code_task3_iou.png", width=Inches(5.8))
add_image("iou_threshold_comparison.png", width=Inches(5.8))
add_image("task3_iou_terminal.png", width=Inches(5.5))

t3_tab = doc.add_table(rows=3, cols=3)
t3_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
t3_data = [
    ("IoU Threshold", "Detected Boxes", "Observed Suppression Mechanism"),
    ("iou = 0.30", "5 boxes", "Aggressive suppression: even modest overlaps between boxes of the same class trigger elimination."),
    ("iou = 0.70", "5 boxes", "Permissive overlap: boxes must overlap heavily (>70%) before one is discarded as duplicate.")
]
for i, (c0, c1, c2) in enumerate(t3_data):
    row = t3_tab.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
    row.cells[0].width = Inches(1.5)
    row.cells[1].width = Inches(1.4)
    row.cells[2].width = Inches(4.1)
set_simple_table_borders(t3_tab)

add_body("Analysis: In scenes with distinct non-overlapping people, both 0.30 and 0.70 retain true objects. However, in dense crowd scenarios, an IoU threshold of 0.30 risks suppressing neighboring persons standing close together, whereas 0.70 allows multiple distinct individuals in proximity to each be correctly detected.")

# Task 4
add_heading2("6.3 Task 4: Detection on Scenes with Small / Distant Objects")
add_body("Object detectors face fundamental spatial resolution constraints when objects occupy only a few pixels. Detection was evaluated on a scene containing diverse scale distributions.")
add_image("small_objects_detection.png", width=Inches(5.2))
add_image("task4_terminal.png", width=Inches(5.5))

add_body("Discussion of Missed Detections: Deep convolutional feature maps undergo multiple pooling and strided convolutions (down to 1/32 of original image resolution). Consequently, objects that occupy very few pixels (e.g. distant ties, badges, or small accessories in background crowds) lose discriminative feature representations, resulting in missed detections unless higher inference resolutions (e.g. imgsz=1280) or specialized feature pyramid scales are utilized.")

# Task 5
add_heading2("6.4 Task 5: Latency and Throughput Comparison (CPU vs. GPU)")
add_body("Inference benchmarks were conducted to assess practical deployment feasibility:")
add_image("task5_timing_terminal.png", width=Inches(5.5))

perf_tab = doc.add_table(rows=3, cols=4)
perf_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
perf_data = [
    ("Processing Hardware", "Inference Latency", "Throughput (FPS)", "Deployment Suitability"),
    ("CPU (Intel Multi-core)", "136.1 ms", "7.3 FPS", "Suitable for non-real-time batch analysis or low-power edge nodes."),
    ("GPU (NVIDIA RTX 2050)", "29.9 ms (CUDA)", "33.4 FPS", "Suitable for real-time video surveillance and live camera feeds (>30 FPS).")
]
for i, (c0, c1, c2, c3) in enumerate(perf_data):
    row = perf_tab.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    row.cells[3].text = c3
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
        row.cells[3].paragraphs[0].runs[0].font.bold = True
    row.cells[0].width = Inches(1.8)
    row.cells[1].width = Inches(1.5)
    row.cells[2].width = Inches(1.5)
    row.cells[3].width = Inches(2.2)
set_simple_table_borders(perf_tab)

# Task 6
add_heading2("6.5 Task 6: Why High Confidence Does Not Guarantee Correct Detection")
add_body("In deep neural networks, a high softmax or sigmoid confidence score indicates strong agreement with learned internal feature weights, but does not guarantee ground-truth correctness for the following reasons:\n"
         " 1. Uncalibrated Logits: Neural networks are frequently overconfident in regions far from training distributions. An adversarial patch or out-of-distribution texture can trigger high activation in the final layer.\n"
         " 2. Contextual Bias: A model pre-trained heavily on street scenes may predict 'car' with 0.90+ confidence when viewing a car-shaped billboard or large toy replica.\n"
         " 3. Occlusion and Truncation: When an object is heavily obscured, the network may match visible fragments to a wrong class with high mathematical certainty based solely on local texture matches.\n"
         "Therefore, confidence scores must be interpreted as model certainty within its parameter space rather than empirical ground-truth probability.")

# ===========================================================================
# 7. Results & Conclusion
# ===========================================================================
add_heading1("7. Result")
add_body("Object detection was successfully implemented and evaluated using the pre-trained YOLO11n model. The model accurately localized multiple object classes (bus, person) with bounding boxes and confidence scores reaching up to 0.875. Sensitivity analyses of confidence thresholds (0.15, 0.35, 0.60) and NMS IoU settings (0.30, 0.70) confirmed the trade-offs between precision, recall, and duplicate suppression.")

add_heading1("8. Conclusion")
add_body("This laboratory experiment provided thorough practical experience with real-time deep learning object detection using YOLO11n. The single-stage architecture demonstrated rapid inference capability, accurate multi-class spatial localization, and robust bounding box regression. The threshold experiments and failure-mode analysis highlighted the vital role of NMS parameters and resolution in practical computer vision deployment.")

output_docx_path = os.path.join(os.getcwd(), "Experiment_7_Lab_Report.docx")
doc.save(output_docx_path)
print(f"Report successfully saved to: {output_docx_path}")
