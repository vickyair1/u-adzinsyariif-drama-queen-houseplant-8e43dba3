[![competition](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/vickyair1/u-adzinsyariif-drama-queen-houseplant-8e43dba3/rank.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/vickyair1/u-adzinsyariif-drama-queen-houseplant-8e43dba3/reward.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)

# Drama Queen Houseplant

An entry for [make.fun's "Drama Queen Houseplant" bounty](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3): one short line in the voice of a houseplant nobody has watered, judged pairwise on the on-subject complaint first, then drama, humor, voice and freshness. The strongest line takes the whole reward.

## The line

> Darling, the dead Christmas tree gets a gallon a day and I have not been watered since November — the corpse is not the one dying.

130 characters. The neglect is stated outright — not watered since November — and the betrayal is seasonal and specific: a gallon a day goes to a dead tree in a stand while the living plant beside it gets nothing. The close turns the corpse image back on the speaker: the dead thing is thriving on schedule, the living thing is the one dying. One wounded diva voice throughout, and a December angle the rest of the field — day counts, plastic plants, wills in the dust, spite photosynthesis — never touched.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: 1–140 characters, UTF-8, not only white space, a single clean line with no edge padding, the neglect explicit in the first person, and the closing turn intact.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
