# English (with Arabic)

53 lessons in 10 units: words (units 1 to 8), grammar (9), reading (10). Sentences, stories and translations are our own.

- `words.txt`: one line for each word: `word | Arabic | small picture | sentence with the word in [ ]`. A new lesson starts with `== unit-lesson | title`. The questions are made from these lines.
- `content.py`: grammar lessons and stories. `lib.py`: question makers.
- `fig.js`: word list, listen buttons (the voice of the phone), pictures, stories.
- `summary.txt`, `examples.txt`, `tricks.txt`: like the other courses.

Build: `python3 probability/build.py`, then `python3 space/pdf.py` for the PDF.
