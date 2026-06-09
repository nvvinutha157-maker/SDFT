from image_processing import process_image
from text_analysis import extract_text
import re

def detect_forgery(image_path):

    image, gray = process_image(image_path)

    text = extract_text(gray)

    reg_match = re.search(r'\d{8,12}', text)

    if reg_match:
        register_number = reg_match.group()
    else:
        register_number = None

    database_records = [
        "20220404887",
        "20220404888",
        "20220404889"
    ]

    if register_number in database_records:
        status = "Genuine"
        score = 100
    else:
        status = "Suspicious"
        score = 20

    return {
        "status": status,
        "score": score,
        "register_number": register_number,
        "text": text
    }