# sections — the text of every quantity in the passport

One renderer per quantity: `sync_text` for P_sync, `rule_word_text` for H, `background_text` for F. A renderer takes the section of
its quantity and the names of its figures by the plan and returns the lines of its part of `passport.md`: the fit, the spread, the
laws, the level with its terms, the capacities, the tables of the bins and the links to the figures. A quantity without laws gets a
sentence instead of the laws. Every renderer keeps the title of its quantity in `TITLE`.
`conditions_text` writes the part that opens the document: how the passport was made. `capacities_text` writes the main capacities
that follow it, the zero point and the level of the capacities for the part of the formula, and the capacities of a quantity for
its section. `stress_test_text` writes the standard stress test: the point of 50% and the kinds of errors as two tables and how
the test is defined, or a sentence with the status of a test without a point.

## Key signatures

    conditions_lines(passport) -> list[str]
    main_capacities_lines(passport) -> list[str]
    zero_point_lines() -> list[str]; capacities_lines(quantity, section) -> list[str]
    stress_test_lines(section) -> list[str]
    sync_lines(section, figures) -> list[str]
    rule_word_lines(section, figures) -> list[str]
    background_lines(section, figures) -> list[str]

## Boundaries

The renderers compute nothing; the cells shared by the quantities live in `../text_cells.py`.
