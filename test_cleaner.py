from cleaner import normalize_arabic, remove_diacritics, remove_tatweel


def test_remove_diacritics():
    assert remove_diacritics("مَرْحَباً") == "مرحبا"


def test_remove_tatweel():
    assert remove_tatweel("جَدِيــــد") == "جَدِيد"


def test_normalize_arabic_default():
    text = "أَهْلاً   وَسَهْلاً إلى عَلَى مَشْرُوعٍ جَدِيــــدٍ"
    expected = "اهلا وسهلا الي علي مشروع جديد"
    assert normalize_arabic(text) == expected


def test_normalize_ta_marbuta():
    assert normalize_arabic("المدرسة", normalize_ta_marbuta=True) == "المدرسه"