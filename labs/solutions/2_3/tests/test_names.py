"""normalise_name and name_key as tables of cases (lab 2.3). Rules N1 to N7.

The names are pseudo-names built from syllables that are not real names.
"""

import pytest

from regtidy.names import name_key, normalise_name


@pytest.mark.parametrize(
    "raw, printed",
    [
        pytest.param(None, None, id="N1-none"),
        pytest.param("", None, id="N1-empty"),
        pytest.param("   ", None, id="N1-spaces"),
        pytest.param("  Vorquel \t  Tazmirk ", "Vorquel Tazmirk", id="N2-spaces-inside"),
        pytest.param("دُوزْنَاق", "دوزناق", id="N3-diacritics"),
        pytest.param("قرطـيز", "قرطيز", id="N3-tatweel"),
        pytest.param("pELLUNOX quarvel", "Pellunox Quarvel", id="N4-latin-case"),
        pytest.param("zindrup  أزبوقة", "Zindrup أزبوقة", id="N2-N4-mixed-script"),
    ],
)
def test_printed_name(raw, printed):
    assert normalise_name(raw) == printed


@pytest.mark.parametrize("raw", ["Mobrexa 2", "إندريب ٢"], ids=["N5-western-digit", "N5-arabic-indic-digit"])
def test_name_with_a_digit_is_refused(raw):
    with pytest.raises(ValueError):
        normalise_name(raw)


@pytest.mark.parametrize(
    "one, other",
    [
        pytest.param("أزبوقة", "ازبوقة", id="N6-hamza-above"),
        pytest.param("إندريب", "اندريب", id="N6-hamza-below"),
        pytest.param("آبرونيز قرطيز", "ابرونيز قرطيز", id="N6-madda"),
        pytest.param("أزبوقة", "ازبوقه", id="N6-taa-marbuta"),
        pytest.param("دوزناقى", "دوزناقي", id="N6-alef-maqsura"),
        pytest.param("TAZMIRK zindrup", "Tazmirk Zindrup", id="N7-latin-case"),
    ],
)
def test_same_key(one, other):
    assert name_key(one) == name_key(other)
