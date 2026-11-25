"""Fixtures shared by every test file in tests/ (lab 2.3)."""

import pytest

SAMPLE = (
    "reg_code,name,birth_date,event,bib\n"
    "REG-K00901,  vorquel  tazmirk ,1986-11-20,EV-26A,BIB-A0901\n"
    "REG-K00902,أزبوقة إندريب,٠٥/٠٣/١٩٩٠,EV-26A,BIB-A0902\n"
    "REG-K00903,,2001-03-14,EV-26B,BIB-B0903\n"
    "REG-K00904,Pellunox Quarvel,31/04/1990,EV-26A,BIB-A0904\n"
)


@pytest.fixture
def registration_file(tmp_path):
    """A small registration file in a temporary folder: two good rows and two that are rejected.

    Written with a byte-order mark, as the sign-up form's export writes it (rule F1).
    """
    path = tmp_path / "registrations.csv"
    path.write_text(SAMPLE, encoding="utf-8-sig", newline="")
    return path
