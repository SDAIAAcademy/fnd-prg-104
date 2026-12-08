"""normalise_name and name_key: partitions of rules N1 to N7 (lab 2.2).

The names are pseudo-names built from syllables that are not real names.
"""

import pytest

from regtidy.names import name_key, normalise_name


@pytest.mark.parametrize("missing", [None, "", "   "])
def test_missing_name_is_none(missing):  # N1
    assert normalise_name(missing) is None


def test_spaces_inside_become_one():  # N2
    assert normalise_name("  Vorquel \t  Tazmirk ") == "Vorquel Tazmirk"


def test_arabic_diacritics_are_removed():  # N3
    assert normalise_name("دُوزْنَاق") == "دوزناق"


def test_tatweel_is_removed():  # N3
    assert normalise_name("قرطـيز") == "قرطيز"


def test_latin_words_get_one_capital():  # N4
    assert normalise_name("pELLUNOX quarvel") == "Pellunox Quarvel"


def test_arabic_and_latin_in_one_name():  # N2 and N4, mixed script
    assert normalise_name("zindrup  أزبوقة") == "Zindrup أزبوقة"


def test_western_digit_is_refused():  # N5
    with pytest.raises(ValueError):
        normalise_name("Mobrexa 2")


def test_arabic_indic_digit_is_refused():  # N5
    with pytest.raises(ValueError):
        normalise_name("إندريب ٢")


def test_key_unifies_alef_with_hamza_above_and_below():  # N6
    assert name_key("أزبوقة") == name_key("ازبوقة")
    assert name_key("إندريب") == name_key("اندريب")


def test_key_unifies_alef_with_madda():  # N6: the seeded defect
    assert name_key("آبرونيز قرطيز") == name_key("ابرونيز قرطيز")


def test_key_writes_taa_marbuta_as_haa():  # N6
    assert name_key("أزبوقة") == "ازبوقه"


def test_key_writes_alef_maqsura_as_yaa():  # N6
    assert name_key("دوزناقى") == name_key("دوزناقي")


def test_key_ignores_latin_case():  # N6 and N7
    assert name_key("TAZMIRK zindrup") == name_key("Tazmirk Zindrup")


def test_key_of_a_missing_name_is_none():  # N1 through N7
    assert name_key("") is None
