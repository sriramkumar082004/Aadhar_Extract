import pytesseract
import cv2


# Image Path 
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Read Aadhar Image
image = cv2.imread(r"D:\Ocr_test\Sample-Images-of-real-Aadhar-card1.png")

# Convert Image to Grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Extraxt Text from Image
text = pytesseract.image_to_string(gray)

print("Extracted Text:")

print(text)
