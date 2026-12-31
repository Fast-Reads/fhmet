# Biology

28 lessons in 7 units, from the basics to the advanced part: Answer like a scientist, The cell and its chromosomes, DNA, The cell cycle, From gene to protein, Enzymes, Read the DNA of a person.

- `lib.py`: question makers. `les(...)` makes one lesson from its words, true/false sentences, own questions, written questions and text. Each level is filled to 20 questions.
- `content1.py` (units 1 to 4), `content2.py` (units 5 to 7): the lessons.
- `fig.js`: drawings `[[S =name:options 0]]` and moving pictures (`@ bmit`, `@ brep`, `@ bdna`, `@ btrl`, `@ benz`).
- `summary.txt`, `examples.txt`, `tricks.txt`: the summary of each lesson, one example for each, and all the tricks.
- The solved exams are in `exams/biology.txt`.

Build: `python3 probability/build.py`, then `python3 space/pdf.py` for the PDF. Nothing here is edited in `index.html`.
