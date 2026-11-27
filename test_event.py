from event import registration

def test_student():
    assert registration("disha", "student", 2) == 1000

def test_faculty():
    assert registration("Urvi", "faculty", 3) == 3000

def test_industry_mem():
    assert registration("Bansi", "industry_mem", 1) == 1500

def test_other():
    assert registration("Abs", "others", 0) == 0