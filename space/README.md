# Units "Space" and "Vectors in space", and 4 lessons in other units (Math)
- `content.py`, `content2.py`: the two units (numbers 20 and 21).
- `content3.py`: Roots of a cubic (in Quadratic equations), Tangent from a point and Biggest and smallest (in Derivatives), Graphs with |x| (in Graph problems). `PLACE` says where each one goes. Lesson numbers used: 6-21, 1-21, 1-22, 4-21.
- `order.js`: **the order of all the units** and their group names.
- `move.js`: keeps old links and saved scores of these 4 lessons working.
- `build.py`: question makers (answers are computed). `fig.js`, `xp.js`: drawings. `abs.json`, `abs.js`: lesson "Graphs with |x|".

The builder also reads the folder `physics/` (units 20 Motion and 21 Projectiles of Physics). See `physics/README.md`.

**After every new build of index.html, run:** `python3 probability/build.py`. It puts Probability and all of this back in the page. Running it twice changes nothing.
