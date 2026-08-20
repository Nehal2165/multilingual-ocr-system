import argparse
from pathlib import Path
import cv2
import pytesseract
from preprocess import preprocess_image


def check_language(requested_lang):
    available = set(pytesseract.get_languages(config=""))
    requested = requested_lang.split("+")
    missing = [lang for lang in requested if lang not in available]
    if missing:
        raise RuntimeError(
            "Missing Tesseract language pack(s): " + ", ".join(missing) +
            ". Run `tesseract --list-langs` and install the required traineddata files."
        )


def run_ocr(image_path, language="eng", psm=6):
    image = cv2.imread(str(image_path))
    if image is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")
    check_language(language)
    processed = preprocess_image(image)
    config = f"--oem 3 --psm {psm}"
    text = pytesseract.image_to_string(processed, lang=language, config=config)
    return text.strip(), processed


def main():
    parser = argparse.ArgumentParser(description="Multilingual OCR using OpenCV + Tesseract")
    parser.add_argument("--image", required=True, help="Path to input image")
    parser.add_argument("--lang", default="eng", help="Language code, e.g. eng, hin+eng, fra")
    parser.add_argument("--psm", type=int, default=6, help="Tesseract page segmentation mode")
    parser.add_argument("--output", default=None, help="Output text file")
    parser.add_argument("--save-preprocessed", action="store_true")
    args = parser.parse_args()

    image_path = Path(args.image)
    text, processed = run_ocr(image_path, args.lang, args.psm)
    output_path = Path(args.output) if args.output else Path("data/output") / f"{image_path.stem}_ocr.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")

    if args.save_preprocessed:
        preprocessed_path = output_path.parent / f"{image_path.stem}_preprocessed.png"
        cv2.imwrite(str(preprocessed_path), processed)
        print(f"Preprocessed image: {preprocessed_path}")

    print("\n" + "=" * 50)
    print("OCR RESULT")
    print("=" * 50)
    print(text if text else "[No text detected]")
    print("=" * 50)
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
