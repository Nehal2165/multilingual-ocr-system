# Multilingual OCR System

A multilingual Optical Character Recognition (OCR) system built with **Python, OpenCV and Tesseract OCR**. The project preprocesses document images to improve text recognition and supports multiple Tesseract language packs.

## Features

- Multilingual OCR using Tesseract
- Supports combinations such as `hin+eng`
- OpenCV preprocessing pipeline
- Denoising with Non-Local Means
- CLAHE contrast enhancement
- Adaptive thresholding
- Morphological noise removal
- Command-line interface
- Saves extracted text to `.txt`
- Optional saving of the preprocessed image

## Supported Languages

The project can use any language installed in Tesseract. Common examples include:

`eng`, `hin`, `ben`, `guj`, `kan`, `mal`, `mar`, `pan`, `tam`, `tel`, `urd`, `deu`, `fra`, `spa`, `ita`, `por`.

This gives 15+ possible languages when the corresponding Tesseract language data is installed.

## Architecture

```text
Input Image
    ↓
Resize / Normalize
    ↓
Grayscale Conversion
    ↓
Denoising
    ↓
CLAHE Contrast Enhancement
    ↓
Adaptive Thresholding
    ↓
Morphological Cleanup
    ↓
Tesseract OCR
    ↓
Extracted Text
```

## Installation

### Python packages

```bash
pip install -r requirements.txt
```

### Tesseract OCR

Install Tesseract OCR separately. On Windows, verify it is available with:

```bash
tesseract --version
```

Then check language packs:

```bash
tesseract --list-langs
```

Install the required `.traineddata` files for languages you want to recognize.

## Run the project

Put an image into `data/input/` and run:

```bash
python src/ocr.py --image data/input/sample.png --lang eng
```

Hindi + English:

```bash
python src/ocr.py --image data/input/sample.png --lang hin+eng
```

French:

```bash
python src/ocr.py --image data/input/sample.png --lang fra
```

Save the preprocessed image too:

```bash
python src/ocr.py --image data/input/sample.png --lang eng --save-preprocessed
```

The OCR text is saved in `data/output/`.

## Accuracy Evaluation

For a portfolio project, accuracy should be measured on a labelled test set rather than assumed. Useful metrics are Character Error Rate (CER) and Word Error Rate (WER). The resume claim of 92%+ accuracy should only be used if you actually benchmark the system and obtain that result.

## Resume Description

**Multilingual OCR System | Python, OpenCV, Tesseract OCR**

- Developed a multilingual OCR pipeline supporting 15+ languages using Tesseract OCR and OpenCV.
- Improved recognition robustness through denoising, CLAHE-based contrast enhancement, adaptive thresholding and morphological operations.
- Built a reusable preprocessing and OCR pipeline with language selection, command-line execution and text-file output.
