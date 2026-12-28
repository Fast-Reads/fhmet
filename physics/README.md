# Physics units
Every `contentN.py` here is built, in order. The builder is `../space/build.py`.

| file | units |
|---|---|
| `content1.py` | 20 Motion |
| `content2.py` | 21 Projectiles and satellites (lessons 1 to 4) |
| `content3.py` | 21 lesson 5 (Satellites), 22 Center of inertia |
| `content4.py` | 23 Rotation |
| `content5.py` | 24 Work and energy |
| `content6.py` | 25 Waves, 26 Interference, 27 Sound |
| `content7.py` | 28 Electric field, 29 Capacitors |
| `content8.py` | 30 Magnetic field, 31 Laplace's force |

- `fig.js`, `fig2.js`, `fig3.js`: drawings `[[S ~kind:data 0]]` and the moving pictures (`@ name` in a lesson).
- The order and the groups of the units are at the end of `../space/order.js`.
- Numbers in the questions are ours. The program follows the chapters of the class book. g = 10 m/s², unless the question says another value.
- Next units: use 32, 33, ... Tags of the questions start with `P`, `X` or `M` (capital). Names of the question makers start with `z`, `y`, `x` or `m`. Math uses the others: a clash changes Math questions.
- In a formula, do not write `·` inside `\text{}`: it does not show.

**After every new build of index.html, run:** `python3 probability/build.py`
