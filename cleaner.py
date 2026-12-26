import re

# Regex patterns for Arabic text normalization
DIACRITICS_RE = re.compile(r"[\u0617-\u061A\u064B-\u0652]")
TATWEEL_RE = re.compile(r"\u0640+")
ALEF_RE = re.compile(r"[إأآا]")
MULTI_SPACE_RE = re.compile(r"\s+")


def remove_diacritics(text: str) -> str:
    """Remove Arabic diacritics (Tashkeel)."""
    return DIACRITICS_RE.sub("", text)


def remove_tatweel(text: str) -> str:
    """Remove Arabic elongation (Tatweel / Kashida)."""
    return TATWEEL_RE.sub("", text)


def normalize_arabic(
    text: str,
    remove_tashkeel: bool = True,
    normalize_alef: bool = True,
    normalize_ya: bool = True,
    normalize_ta_marbuta: bool = False,
) -> str:
    """Clean and normalize Arabic text for NLP and search pipelines."""
    if remove_tashkeel:
        text = remove_diacritics(text)
    text = remove_tatweel(text)

    if normalize_alef:
        text = ALEF_RE.sub("ا", text)
    if normalize_ya:
        text = text.replace("ى", "ي")
    if normalize_ta_marbuta:
        text = text.replace("ة", "ه")

    return MULTI_SPACE_RE.sub(" ", text).strip()


if __name__ == "__main__":
    sample = "مَرْحَبَاً بِكُمْ   فِي مَشْرُوعٍ جَدِيــــدٍ!"
    print("Original:", sample)
    print("Cleaned: ", normalize_arabic(sample))