# Chemistry

29 lessons in 7 units, from the basics to the full problems. Each unit uses only the units before it.

1. The basics: ions and formulas, balance, units
2. The mole
3. Solutions
4. Quantities in a reaction
5. Oxidation and reduction
6. Redox potential
7. Balance redox reactions

- `content1.py`: units 1 to 4. `content2.py`: units 5 to 7.
- `les('5-3', ...)` is one lesson: written-by-hand questions and question makers for the 3 levels, then "write the answer" questions, then the lesson text.
- `fig.js`: the drawings and the 5 moving pictures.
- `summary.txt`, `examples.txt`, `tricks.txt`: the same format as in `space/`.
- Write formulas in plain text: `Cu^2+`, `SO4^2-`, `H2O`, `e^-`, `->`. The builder makes the real ones.
- The builder checks the atoms and the charge of the equations that the question makers write. A wrong one stops the build.

After a change: `python3 probability/build.py`, then `python3 space/pdf.py`. Raise the number in `sw.js`.
