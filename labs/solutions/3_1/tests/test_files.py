"""Reading and writing files, each test in its own temporary folder (lab 3.1). Rules F1 to F3."""

from datetime import date

from regtidy.records import OUT_COLUMNS, clean_file, read_registrations, write_clean

RACE_DAY = date(2026, 11, 20)
HEADER = "reg_code,name,birth_date,event,bib\n"


def test_a_byte_order_mark_is_not_part_of_the_first_column(tmp_path):  # F1
    source = tmp_path / "with_mark.csv"
    source.write_text(HEADER + "REG-K00992,Quarvel Pellunox,1990-01-02,EV-26A,BIB-A0992\n",
                      encoding="utf-8-sig", newline="")
    assert read_registrations(source)[0]["reg_code"] == "REG-K00992"


def test_a_file_without_a_mark_reads_the_same(tmp_path):  # F1
    source = tmp_path / "without_mark.csv"
    source.write_text(HEADER + "REG-K00993,Tazmirk Vorquel,1990-01-02,EV-26B,BIB-B0993\n",
                      encoding="utf-8", newline="")
    assert read_registrations(source)[0]["reg_code"] == "REG-K00993"


def test_the_clean_file_has_no_byte_order_mark(tmp_path):  # F2
    row = dict.fromkeys(OUT_COLUMNS, "x")
    target = tmp_path / "clean.csv"
    write_clean([row], target)
    assert not target.read_bytes().startswith(b"\xef\xbb\xbf")


def test_the_clean_file_keeps_the_order_rows_were_read(tmp_path):  # F2
    source = tmp_path / "registrations.csv"
    source.write_text(HEADER
                      + "REG-K00995,Zindrup Mobrexa,1990-01-02,EV-26A,BIB-A0995\n"
                      + "REG-K00994,Pellunox Tazmirk,1991-02-03,EV-26A,BIB-A0994\n",
                      encoding="utf-8", newline="")
    target = tmp_path / "clean.csv"
    clean_file(source, target, RACE_DAY)
    lines = target.read_text(encoding="utf-8").splitlines()
    assert [line.split(",")[0] for line in lines] == ["reg_code", "REG-K00995", "REG-K00994"]


def test_a_rejected_row_is_reported_and_not_written(tmp_path):  # F3
    source = tmp_path / "registrations.csv"
    source.write_text(HEADER + "REG-K00996,,1990-01-02,EV-26A,BIB-A0996\n", encoding="utf-8", newline="")
    target = tmp_path / "clean.csv"
    report = clean_file(source, target, RACE_DAY)
    assert report.rejected == [("REG-K00996", "the name is missing")]
    assert target.read_text(encoding="utf-8").splitlines() == [",".join(OUT_COLUMNS)]
