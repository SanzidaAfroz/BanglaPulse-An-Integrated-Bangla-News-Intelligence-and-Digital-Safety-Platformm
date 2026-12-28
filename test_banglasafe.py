
from src.safety.predict import predict_record

print("=" * 50)
print("BANGLASAFE PREDICTION TEST")
print("=" * 50)

test_texts = [
    "তুমি খুব ভালো একজন মানুষ।",
    "তোর মতো মানুষ সমাজের জন্য ক্ষতিকর।"
]

for i, text in enumerate(test_texts, start=1):

    print(f"\nTest {i}")
    print("Text:", text)

    result = predict_record(text)

    print("Predicted label:", result["predicted_label"])
    print("Probabilities:", result["probabilities"])
    print("Threshold:", result["threshold"])
    print("Human review required:", result["requires_human_review"])
