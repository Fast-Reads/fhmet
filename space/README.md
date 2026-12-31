# Units "Space" and "Vectors in space", and 4 lessons in other units (Math)
- `content.py`, `content2.py`: the two units (numbers 20 and 21).
- `content3.py`: Roots of a cubic (in Quadratic equations), Tangent from a point and Biggest and smallest (in Derivatives), Graphs with |x| (in Graph problems). `PLACE` says where each one goes. Lesson numbers used: 6-21, 1-21, 1-22, 4-21.
- `order.js`: **the order of all the units** and their group names.
- `move.js`: keeps old links and saved scores of these 4 lessons working.
- `build.py`: question makers (answers are computed). `fig.js`, `xp.js`: drawings. `abs.json`, `abs.js`: lesson "Graphs with |x|".

The builder also reads the folder `physics/` (Physics units 20 to 31). See `physics/README.md`. Then it reads `chemistry/`: see `chemistry/README.md`.

**After every new build of index.html, run:** `python3 probability/build.py`. It puts Probability and all of this back in the page. Running it twice changes nothing.

## Clear questions
Every question is a full sentence: it says what we know (the curve, the line, the point) and what to find. No "Domain:", "m = ?" or "Common tangent:".
`clear.py` turns short questions into sentences when we build (Space, Physics 20 to 31, Probability). The older lessons in `index.html` are already written this way: write new questions there as full sentences.

`summary.txt`: the "if this, do this" summary of every lesson (Math and Physics). It is shown under the lesson and in the exercise pages. Edit it, then run `python3 probability/build.py`.

`tricks.txt`: the page "All the tricks" (#math-all, #physics-all, #chemistry-all): the question says this || steps || lessons. After a change in `tricks.txt` or `summary.txt`, run `python3 probability/build.py`, then `python3 space/pdf.py` to make the three PDFs again.

`examples.txt`: one worked example for each lesson summary (key || question || step >> step). In `tricks.txt` the last part of each line is its example.

`wording.py`: the last step of the build. Every question must be clear alone: no "in the last question", no half sentence ("Domain:", "= ?"), and the question fits its answer. Add a new line `old || new` in `FIX` to change a question.
