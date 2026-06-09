from forgery_detector import detect_forgery

result = detect_forgery("document.jpeg")

print("\n===== FORGERY DETECTION RESULT =====\n")
print("Status :", result["status"])
print("Score  :", result["score"])
print("\n===== EXTRACTED TEXT =====\n")
print(result["text"])