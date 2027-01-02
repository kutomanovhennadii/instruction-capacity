# document — `passport.md` and the figures of every quantity

Renders the passport dictionary (`passport_data.json`) into a human-readable document and its figures: 13, and three more for
every quantity with the spread by the load. The document is in English only. Every number comes from the passport dictionary;
nothing is fitted or recomputed here.

## What is here

| Module or folder | Role |
|---|---|
| `renderer` | assembles `passport.md` from the parts of the quantities and writes the figures and the document, each through a temporary file |
| `sections/` | the renderer of every quantity: `sync_text`, `rule_word_text`, `background_text`; of the conditions of the passport, `conditions_text`; of the capacities, `capacities_text`; and of the standard stress test, `stress_test_text` |
| `formula_text` | the formulas of the laws as LaTeX, the symbols and the meanings of their parameters, the text of a law |
| `bin_tables` | the tables of the bins: the bounds, the requests, the value after the correction, the law; of an axis, of the cells and of the slices of a grid |
| `text_cells` | the cells of the text shared by the quantities: the table of the fit, the level with its terms, the table of the capacities with the texts of their statuses, the table of the spread, the links to the figures |
| `number_text` | the numbers of the text and of the labels of the figures: a true minus sign, a small parameter of a law by its significant digits, the precision of a capacity and of a capacity with its error |
| `law_drawings` | the forms of the approximations of the spread, shared by the text and the figures |
| `charts/` | the kinds of figures, the curves of the laws by their forms and the plan of the figures (`config/passport_figures.yaml`) |

## Sections of `passport.md`, in order

The part that a user reads comes first; the part that a specialist checks comes after it.

1. **How this passport was made** - the model, the days of the purchase and of the build, the points, the tokens, the cost, the
   trials, the generation, the protocol, the vocabulary, the licence.
2. **The main capacities** - one table: the instruction and the fatigue capacity of the three quantities by the laws, each with its
   error, a star at a continuation of the law and a note how such a number is obtained; a capacity that the laws do not give is not determined.
3. **The standard stress test** - the numbers of the test at its point as two tables and how the test is defined, or the status of
   a test without a point; a passport without the section `stress_test` has no such part.
4. **The formula** - the formula of the three quantities, the zero point and the level 0.5 of the capacities.
5. **P_sync** - the fit, the laws of the length grid and of the grid of the number of rules and the density, the level with its
   terms, the capacities by the laws with their intervals and by the bins, the tables of the bins, the figures.
6. **H** - the fit, the variance of the shift by the groups of the axes, the laws of the grid, of the density, of the number of
   rules and of the rule number, the level, the capacities, the tables of the bins, the figures.
7. **F** - the same with the laws of the length, of the share of the answer, of the density and of the number of rules.

Every law is written with the form the data chose by the smallest `QAIC` and its fit, its formula on a line of its own, a legend with
a line for every symbol and the table of its parameters with their meanings (`formula_text.law_lines`). The bins are in the text:
every axis and every grid has its table (`bin_tables`), and a slice without a level gives its reason.
A parameter or a half-width smaller than the last printed digit keeps two significant digits (`number_text.parameter`), so a
small parameter that still moves the law, such as `A = 0.00065` at a growing power of the length, never reads as zero.
A capacity is written with its error in the main table and with its interval in the section of its quantity; a value beyond the
measured area is marked as a continuation of the law. A capacity or a
bound that the passport holds as `null` because a floating-point number does not hold it is written as more than 10³⁰⁸. Capacities
by the bins stand next to those by the law. What a status of a capacity says is a table of `text_cells`, not a chain of branches.

## Key signatures

    write_documents(passport, directory, assignment, plan) -> tuple[Path, tuple[Path, ...]]
    render_passport(passport, plan) -> str

## Errors

| Code | When |
|---|---|
| `SPREAD_FORM_UNKNOWN` | an approximation of the spread has a form that no drawing knows (`ContractViolationError`) |
| `FORMULA_UNKNOWN` | a published law has a form without a formula (`ContractViolationError`) |

## Boundaries

The document computes nothing and fits nothing. The names of the figures of a quantity come from the plan of the figures, the same
plan that draws them, so the document links exactly the files that the figures write.

Method: [The passport model](../../../../docs/05-passport-model.md).
