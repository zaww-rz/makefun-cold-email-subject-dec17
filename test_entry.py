from main import ENTRY, render


def test_entry_length_within_limit():
    assert 1 <= len(ENTRY) <= 280


def test_entry_word_limit():
    assert len(ENTRY.split()) < 40


def test_entry_is_one_line_with_single_trailing_newline():
    assert "\n" not in ENTRY
    assert render() == ENTRY + "\n"
    assert render().endswith("\n")
    assert not render().endswith("\n\n")


def test_formula_and_example_match_exactly():
    formula, example = ENTRY.split("; Example: ")
    assert formula == "Formula: Idea to [specific outcome] at [company]"
    # Example fills [specific outcome] = "fill Tuesday hygiene slots"
    # and [company] = "Northwind Dental", keeping the formula's exact frame.
    assert example == "Idea to fill Tuesday hygiene slots at Northwind Dental"
    assert example.startswith("Idea to ")
    assert example.endswith(" at Northwind Dental")
