# Fastest Python Maze Solver

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Yalo-z/maze-py313-solver/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Yalo-z/maze-py313-solver/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

`main.py` reads the mazes in `/input/<id>.in` (blank-line separated
character grids) and writes one shortest-path length per maze to
`/output/<id>.out`, or -1 when S cannot reach E. Small grids and
large open grids use bit-parallel BFS waves over a Python big-int
mask (the newline column is a zero bit, so waves never wrap rows);
wall-dense and long-corridor mazes use a flat bidirectional BFS on
a bytearray with manually unrolled neighbours and the smaller
frontier expanded first. No-wall and adjacent S/E cases return the
Manhattan distance directly. The split was measured on the public
practice pack.

MIT licensed; see `LICENSE`.
