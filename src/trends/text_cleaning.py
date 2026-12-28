
import re
import unicodedata

# Initial Bangla stopword list.
# We will refine it after inspecting the results.

BANGLA_STOPWORDS = {
    "এবং", "ও", "আর", "কিন্তু", "তবে",
    "এই", "ওই", "সে", "তিনি", "তারা",
    "তার", "তাদের", "তাকে", "নিজে",
    "এক", "একটি", "একজন", "কোনো",
    "কোন", "যে", "যা", "যেমন",
    "হয়", "হয়", "হয়ে", "হয়ে",
    "ছিল", "ছিলেন", "আছে", "নেই",
    "করে", "করেন", "করেছে", "করেছেন",
    "হবে", "হতে", "হলেও",
    "জন্য", "থেকে", "পর", "সঙ্গে",
    "মধ্যে", "দিকে", "নিয়ে", "নিয়ে",
    "আরও", "অবশেষে", "এবার",
    "আজ", "গত", "আগামী",
    "একই", "সব", "সবাই",
    "করা", "কোনও", "কোনোভাবে"
}


def clean_bangla_text(text):
    if not isinstance(text, str):
        return ""

    # Normalize Unicode
    text = unicodedata.normalize("NFC", text)

    # Lowercase
    text = text.lower()

    # Keep Bangla characters, English letters, and digits.
    # Remove punctuation and other symbols.
    text = re.sub(r"[^\u0980-\u09FFa-zA-Z0-9\s]", " ", text)

    # Tokenize on whitespace
    tokens = text.split()

    # Remove stopwords and very short tokens
    tokens = [
        token for token in tokens
        if token not in BANGLA_STOPWORDS
        and len(token) > 1
    ]

    return " ".join(tokens)


if __name__ == "__main__":
    samples = [
        "ডেঙ্গুতে ২৪ ঘণ্টায় আরও পাঁচজনের মৃত্যু হয়েছে।",
        "রাজধানীতে পুলিশের অভিযানে মাদকসহ গ্রেপ্তার ৪৭ জন।",
        "বিএনপি দেশে সংঘাতময় পরিস্থিতি তৈরি করছে।"
    ]

    for sample in samples:
        print("\nOriginal:", sample)
        print("Cleaned:", clean_bangla_text(sample))



def inspect_tokens(text):
    cleaned = clean_bangla_text(text)
    return cleaned.split()


if __name__ == "__main__":
    samples = [
        "ডেঙ্গুতে ২৪ ঘণ্টায় আরও পাঁচজনের মৃত্যু হয়েছে।",
        "রাজধানীতে পুলিশের অভিযানে মাদকসহ গ্রেপ্তার ৪৭ জন।",
        "বাংলাদেশের ক্রিকেট দল নিউজিল্যান্ডকে হারিয়েছে।",
        "ইসরাইল ও ইউক্রেনের যুদ্ধ নিয়ে আন্তর্জাতিক সংবাদ।",
        "আদালতে মামলার রায় ঘোষণা করেছেন বিচারক।"
    ]

    for sample in samples:
        print("\nOriginal:", sample)
        print("Tokens:", inspect_tokens(sample))
