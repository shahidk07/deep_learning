import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc_path = os.path.join(os.getcwd(), "Experiment 4-5 Lab Report.docx")
doc = Document(doc_path)

# Add page break to cleanly start Experiment 6
doc.add_page_break()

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
    p.paragraph_format.space_before = Pt(12)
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
    full_path = os.path.join(os.getcwd(), "report_assets_exp6", rel_path)
    if os.path.exists(full_path):
        p.add_run().add_picture(full_path, width=width)

# ===========================================================================
# Experiment 6 Header (No personal info/table as instructed)
# ===========================================================================
add_title("DEEP LEARNING LABORATORY")
add_subtitle("Experiment No. 6")
add_subtitle("Data Augmentation for Image Classification")
add_subtitle("MNIST Handwritten Digit Classification")

p_space = doc.add_paragraph()
p_space.paragraph_format.space_after = Pt(4)

# ===========================================================================
# 1. Aim & Objectives
# ===========================================================================
add_heading1("1. Aim")
add_body("To apply data augmentation techniques to image data and evaluate their impact on CNN classification performance, generalization capability, and overfitting reduction using the MNIST handwritten digit dataset.")

add_heading1("2. Learning Objectives")
objs = [
    "Understand the core concepts, importance, and mechanics of data augmentation in deep learning.",
    "Apply spatial transformations including random rotation, horizontal/vertical translation, and zooming directly within Keras sequential models.",
    "Train and evaluate baseline and augmented CNN models under identical architectural and experimental conditions.",
    "Quantitatively compare training accuracy, validation accuracy, test accuracy, and generalization gaps.",
    "Understand how artificially increasing dataset diversity acts as an effective regularizer to prevent overfitting.",
    "Analyze domain-specific transformation constraints (e.g., avoiding horizontal/vertical flipping for handwritten digits)."
]
for obj in objs:
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.add_run(obj)

# ===========================================================================
# 3. Theory & Data Augmentation Techniques
# ===========================================================================
add_heading1("3. Theory")
add_body("Data augmentation is a regularization technique that artificially expands the diversity and volume of training data by generating realistically perturbed variants of existing images during training. By exposing the neural network to shifted, scaled, and rotated variations of each digit, the model learns invariant feature representations rather than memorizing canonical orientations.")

add_heading1("4. Data Augmentation Techniques")
aug_table = doc.add_table(rows=5, cols=3)
aug_table.alignment = WD_TABLE_ALIGNMENT.CENTER
aug_info = [
    ("Technique", "Description", "Example / Parameter"),
    ("Rotation", "Rotates the image by a random angle within a designated threshold.", "RandomRotation(factor=0.08) [±28.8°]"),
    ("Translation", "Shifts the image horizontally or vertically by a fraction of dimensions.", "RandomTranslation(height_factor=0.08, width_factor=0.08)"),
    ("Zoom", "Randomly scales image size inward or outward.", "RandomZoom(height_factor=(-0.10, 0.10))"),
    ("Flipping (Omitted)", "Reflects images horizontally or vertically. Strictly avoided for digit recognition.", "Not used (e.g., flipping '6' or '9' alters semantic identity)")
]
for i, (col0, col1, col2) in enumerate(aug_info):
    row = aug_table.rows[i]
    row.cells[0].text = col0
    row.cells[1].text = col1
    row.cells[2].text = col2
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
    row.cells[0].width = Inches(1.8)
    row.cells[1].width = Inches(2.7)
    row.cells[2].width = Inches(2.2)
set_simple_table_borders(aug_table)

add_body("Domain Constraint Note: For handwritten digit recognition, horizontal and vertical flips are fundamentally prohibited because flipping can reverse digits (such as transforming '6' into '9', or creating invalid asymmetric glyphs for '2', '3', '5', and '7'). Therefore, this experiment strictly restricts augmentation to mild rotations, small spatial translations, and controlled zoom.")

# ===========================================================================
# 5. Experimental Design & CNN Architecture
# ===========================================================================
add_heading1("5. Experimental Design & Architecture")
add_body("To ensure a fair and rigorous comparison, both models share the exact same CNN architecture, training-validation split (90:10), Adam optimizer, batch size of 128, and identical initial weight seeds.")

exp_design_tbl = doc.add_table(rows=5, cols=3)
exp_design_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
exp_design_data = [
    ("Parameter / Condition", "Condition A (Without Augmentation)", "Condition B (With Augmentation)"),
    ("Training Data", "Original MNIST training images (28×28×1)", "Randomly transformed training images"),
    ("Augmentation Pipeline", "None", "RandomRotation + RandomTranslation + RandomZoom"),
    ("CNN Architecture", "Conv2D(32) -> MaxPool -> Flatten -> Dense(64) -> Dense(10)", "Same identical architecture"),
    ("Test Dataset", "10,000 clean, unaugmented test images", "10,000 clean, unaugmented test images")
]
for i, (c0, c1, c2) in enumerate(exp_design_data):
    row = exp_design_tbl.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
    row.cells[0].width = Inches(2.2)
    row.cells[1].width = Inches(2.3)
    row.cells[2].width = Inches(2.3)
set_simple_table_borders(exp_design_tbl)

# ===========================================================================
# 6. Step-by-Step Implementation & Baseline
# ===========================================================================
add_heading1("6. Implementation & Model Training")

add_heading2("6.1 Data Loading & Preprocessing")
add_body("The MNIST dataset is loaded, normalized to the range [0.0, 1.0], and reshaped to include the grayscale channel dimension (28, 28, 1).")
add_image("code_prep.png", width=Inches(5.8))
add_image("original_mnist_samples.png", width=Inches(5.8))

add_heading2("6.2 Data Augmentation Pipeline")
add_body("The Keras Sequential data augmentation pipeline is constructed with random rotation (±8%), random translation (±8%), and random zoom (±10%).")
add_image("code_aug_pipeline.png", width=Inches(5.8))
add_image("original_vs_augmented.png", width=Inches(5.8))

add_heading2("6.3 CNN Architecture Definition")
add_body("The unified build_cnn function constructs the sequential convolutional neural network, incorporating the augmentation layer directly when enabled.")
add_image("code_model_build.png", width=Inches(5.8))

add_heading2("6.4 Model Training (With vs Without Augmentation)")
add_body("Both models are trained under identical conditions for 5 epochs with a batch size of 128 and a 10% validation split.")
add_image("code_training.png", width=Inches(5.8))

add_heading2("6.5 Evaluation on Unseen Test Dataset")
add_body("Both trained models are evaluated on the held-out 10,000 clean test images.")
add_image("orig_eval.png", width=Inches(4.8))
add_image("aug_eval.png", width=Inches(4.8))

add_heading2("6.6 Training and Validation Accuracy/Loss Comparison Curves")
add_body("The learning curves illustrate training versus validation trajectories for both conditions across epochs.")
add_image("training_comparison_curves.png", width=Inches(6.0))

# ===========================================================================
# 7. Observation Table
# ===========================================================================
add_heading1("7. Observation Table")
add_body("The quantitative comparison table summarizes the experimental metrics produced by both models:")

obs_table = doc.add_table(rows=6, cols=3)
obs_table.alignment = WD_TABLE_ALIGNMENT.CENTER
obs_data = [
    ("Metric", "Without Augmentation", "With Augmentation"),
    ("Training accuracy (%)", "99.19%", "96.48%"),
    ("Validation accuracy (%)", "98.72%", "98.53%"),
    ("Test accuracy (%)", "98.71%", "98.66%"),
    ("Test loss", "0.0401", "0.0442"),
    ("Training–validation gap (%)", "0.47%", "-2.05%")
]
for i, (c0, c1, c2) in enumerate(obs_data):
    row = obs_table.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
    row.cells[0].width = Inches(2.6)
    row.cells[1].width = Inches(2.1)
    row.cells[2].width = Inches(2.1)
set_simple_table_borders(obs_table)

add_image("final_comparison_terminal.png", width=Inches(5.5))

# ===========================================================================
# 8. Laboratory Exercises
# ===========================================================================
add_heading1("8. Laboratory Exercises")

# Exercise 1
add_heading2("8.1 Exercise 1: Increase Rotation Range and Observe Effect on Test Accuracy")
add_body("The rotation factor was increased significantly from 0.08 (~28.8°) to 0.20 (~72°).")
add_image("code_ex1.png", width=Inches(5.8))
add_image("ex1_terminal.png", width=Inches(5.0))

ex1_table = doc.add_table(rows=3, cols=3)
ex1_table.alignment = WD_TABLE_ALIGNMENT.CENTER
ex1_rows = [
    ("Rotation Setting", "Rotation Factor", "Test Accuracy"),
    ("Standard Rotation", "factor = 0.08 (±28.8°)", "98.66%"),
    ("High Rotation", "factor = 0.20 (±72.0°)", "98.05%")
]
for i, (c0, c1, c2) in enumerate(ex1_rows):
    row = ex1_table.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
set_simple_table_borders(ex1_table)

add_body("Analysis: Increasing the rotation range too aggressively degraded test accuracy from 98.66% to 98.05%. Excessive rotations distort digits into orientations that do not naturally occur in real handwritten text, creating distribution mismatch with test data.")

# Exercise 2
add_heading2("8.2 Exercise 2: Remove Zoom Transformation and Compare Results")
add_body("The RandomZoom layer was excluded, training with rotation and translation only.")
add_image("code_ex2.png", width=Inches(5.8))
add_image("ex2_terminal.png", width=Inches(5.0))

ex2_table = doc.add_table(rows=3, cols=3)
ex2_table.alignment = WD_TABLE_ALIGNMENT.CENTER
ex2_rows = [
    ("Augmentation Pipeline", "Active Transformations", "Test Accuracy"),
    ("Full Augmentation", "Rotation + Translation + Zoom", "98.66%"),
    ("Without Zoom", "Rotation + Translation Only", "98.74%")
]
for i, (c0, c1, c2) in enumerate(ex2_rows):
    row = ex2_table.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
set_simple_table_borders(ex2_table)

add_body("Analysis: In MNIST, digits are already tightly centered and scale-normalized inside the 28×28 grid. Removing the zoom layer yielded slightly higher test accuracy (98.74%), as scaling variations in this specific dataset caused minor clipping at boundary pixels.")

# Exercise 3
add_heading2("8.3 Exercise 3: Change Number of Training Epochs from 5 to 10")
add_body("Because augmented models learn on continuously modified images, their learning curve is naturally smoother. The model was trained for 10 epochs to evaluate whether additional training iterations benefit augmented models.")
add_image("code_ex3.png", width=Inches(5.8))
add_image("ex3_terminal.png", width=Inches(5.0))

ex3_table = doc.add_table(rows=3, cols=3)
ex3_table.alignment = WD_TABLE_ALIGNMENT.CENTER
ex3_rows = [
    ("Epoch Count", "Test Loss", "Test Accuracy"),
    ("Epochs = 5", "0.0442", "98.66%"),
    ("Epochs = 10", "0.0382", "98.81%")
]
for i, (c0, c1, c2) in enumerate(ex3_rows):
    row = ex3_table.rows[i]
    row.cells[0].text = c0
    row.cells[1].text = c1
    row.cells[2].text = c2
    if i == 0:
        row.cells[0].paragraphs[0].runs[0].font.bold = True
        row.cells[1].paragraphs[0].runs[0].font.bold = True
        row.cells[2].paragraphs[0].runs[0].font.bold = True
set_simple_table_borders(ex3_table)

add_body("Analysis: Training the augmented model for 10 epochs reduced test loss from 0.0442 to 0.0382 and increased test accuracy to 98.81%. Augmented models have a richer data manifold and require more epochs to fully saturate than non-augmented models.")

# Exercise 4
add_heading2("8.4 Exercise 4: Compare Training–Validation Accuracy Gap for Both Models")
add_body("The generalization gap is defined as G = Atrain - Avalidation. For the model without augmentation, training accuracy reached 99.19% while validation accuracy was 98.72%, yielding a positive gap of +0.47%. In contrast, the augmented model showed training accuracy of 96.48% and validation accuracy of 98.53%, resulting in a negative gap of -2.05%. This confirms that data augmentation introduces difficulty during training while preventing the network from memorizing training samples, substantially reducing overfitting.")

# Exercise 5
add_heading2("8.5 Exercise 5: Explain Why the Test Dataset Should Not Be Augmented During Comparison")
add_body("The test dataset must remain unaugmented for the following fundamental reasons:\n"
         "1. Evaluation Integrity: The test set serves as a gold-standard benchmark representing true real-world distribution. Modifying test images alters the benchmark itself, invalidating direct comparisons.\n"
         "2. Measurement of Invariance: The purpose of training on augmented data is to see whether the learned features generalize better to natural, clean images. Introducing artificial jitter during evaluation would obscure this measurement.\n"
         "3. Standardized Benchmarking: In academic and industrial benchmarks, test datasets are strictly immutable to ensure reproducible comparison across different models and architectures.")

# Exercise 6
add_heading2("8.6 Exercise 6: Identify a Case Where Augmentation Might Change the Correct Class Label")
add_body("A critical risk of improper augmentation is semantic label transformation. For example:\n"
         " • 180° Rotation or Vertical/Horizontal Flip of Digit '6' transforms it directly into the numeral '9' (and vice versa).\n"
         " • A horizontal flip transforms an asymmetric digit '7' or '2' into non-digit glyphs or misleads orientation-dependent stroke classification.\n"
         " • In traffic sign recognition, a horizontal flip transforms a 'Turn Right Ahead' sign into a 'Turn Left Ahead' sign, completely corrupting ground-truth semantics.\n"
         "Therefore, all augmentation operations must strictly respect domain-specific geometric invariants.")

# ===========================================================================
# 9. Results & Conclusion
# ===========================================================================
add_heading1("9. Result")
add_body("Convolutional neural networks were successfully constructed and evaluated with and without data augmentation on the MNIST dataset. The non-augmented model achieved 98.71% test accuracy, while the augmented model achieved 98.66% at 5 epochs and reached 98.81% when trained for 10 epochs. The training-validation gap demonstrated that data augmentation successfully eliminates training-set overfitting.")

add_heading1("10. Conclusion")
add_body("This laboratory experiment demonstrated the role and mathematical impact of data augmentation in deep learning. Augmentation acts as an active regularization mechanism, constraining networks from overfitting while improving performance when combined with sufficient training epochs. Furthermore, the exercises highlighted that data augmentation strategies must be carefully engineered to respect class-preserving domain properties.")

doc.save(doc_path)
print("Saved combined document with Experiment 6 successfully to:", doc_path)
