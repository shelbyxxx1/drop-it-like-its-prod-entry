# Drop It Like It's Prod

[![Bounty](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![Rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/shelbyxxx1/drop-it-like-its-prod-entry/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![Reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/shelbyxxx1/drop-it-like-its-prod-entry/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)

A tiny, deterministic make.fun bounty entry about getting a second opinion
before dropping production. It uses only the Python 3 standard library, with no
dependencies to install.

## Run

```sh
python3 main.py
```

By default, the program writes to `/output`. To choose another output directory:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

**Warning:** Use a dedicated output directory. Each run creates the directory if
needed, then removes all of its existing contents, including files and nested
directories, before writing `entry.txt`. The output directory itself is never
deleted. Symlinks inside it are removed without deleting their targets.

## Output

`entry.txt` contains exactly this line, encoded as UTF-8 with one trailing LF
newline:

```text
I dropped production only after getting a second opinion. It was me in a fresh context window, but we were unanimous.
```

Successful runs exit with code 0. Repeated runs produce byte-identical output.
