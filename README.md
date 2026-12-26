# ar-text-cleaner
Zero-dependency Python utility for cleaning and normalizing Arabic text for NLP.
# ar-text-cleaner

A lightweight, zero-dependency Python utility for cleaning and normalizing Arabic text for NLP, search indexing, and LLM preprocessing.

## Features
- Remove Arabic diacritics (Tashkeel)
- Remove elongation characters (Tatweel / Kashida)
- Normalize Alef variants (`أ`, `إ`, `آ` → `ا`)
- Normalize final Ya (`ى` → `ي`) and optional Ta Marbuta (`ة` → `ه`)
- Collapse extra whitespace

## Usage

```python
from cleaner import normalize_arabic

text = "مَرْحَباً بِكُمْ   فِي مَشْرُوعٍ جَدِيــــدٍ!"
cleaned = normalize_arabic(text)
print(cleaned)  # مرحبا بكم في مشروع جديد!
