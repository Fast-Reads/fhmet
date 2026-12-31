# Exams

The page `#math-exams`: real exams and exam exercises, with full solutions.

- `math.txt`, `biology.txt`: the text. `== group | name | minutes | note`, `# exercise`, `. text`, `? number | question | lessons`, `- step`, `= answer`, `F drawing`.
- `V function ; x ; signs ; zeros ; values`: a table of variations. `S x ; signs ; zeros ; name ; values`: a table without a function.
- `figs.txt`: the drawings. `name | x and y range | curves | vertical asymptotes | lines | points`.
- `exams.js`: the page. `build.py`: checks every table and every point against its function. A mistake stops the build.

Do not write the name of a school, a teacher or a student.

After a change: `python3 probability/build.py`. Raise the number in `sw.js`.
