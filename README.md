OCR & Barcode/QR Code Scanner

This project extracts text, barcodes, and QR codes from images using a combination of EasyOCR, OpenCV, and ZXing (via Pyzxing). It enhances image quality for better recognition and supports multiple formats.

🚀 Features

✅ Text extraction from raw and enhanced images using EasyOCR

✅ Image enhancement with CLAHE (Contrast Limited Adaptive Histogram Equalization) for better OCR accuracy

✅ Barcode & QR code detection using ZXing (pyzxing wrapper)

✅ Confidence-based text filtering

✅ Supports multiple formats (QR, EAN, Code128, etc.)

🛠️ Tools & Libraries Used

Python

OpenCV – Image preprocessing & enhancement

EasyOCR – Optical Character Recognition

NumPy – Array operations

Pyzxing (ZXing) – Barcode & QR code detection

ZXing.jar – Required Java library for barcode/QR scanning
Project Structure
📦 ocr-barcode-scanner
 ┣ 📂 images
 ┃ ┗ 📜 img.jpg       # Sample input image
 ┣ 📂 zxing
 ┃ ┗ 📜 zxing.jar     # ZXing Java library
 ┣ 📜 scanner.py      # Main script
 ┣ 📜 README.md       # Documentation
 ┗ 📜 requirements.txt

⚙️ Installation

Clone this repository:

git clone https://github.com/your-username/ocr-barcode-scanner.git
cd ocr-barcode-scanner


Create a virtual environment (recommended):

python -m venv venv
source venv/bin/activate   # For Linux/Mac
venv\Scripts\activate      # For Windows


Install dependencies:

pip install -r requirements.txt


Make sure you have Java installed (required for ZXing).

📜 Usage

Run the script with:

python scanner.py


It will:

Extract text from the raw and enhanced image

Detect barcode/QR codes in the image

Print the results in the terminal

📝 Example Output
--- Raw Image Text ---
Parcel ID: 12345 (conf: 0.87)

--- Enhanced Image Text ---
Parcel ID: 12345 (conf: 0.94)

--- Barcode/QR Code Data ---
QR_CODE: https://tracking.example.com/12345

📌 Requirements (requirements.txt)
easyocr
opencv-python
numpy
pyzxing

🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you’d like to improve.

📄 License

This project is licensed under the MIT License.
