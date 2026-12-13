# The Coco Mademoiselle Copycat Perfume Recipe

[![The Coco Mademoiselle Copycat Perfume Recipe](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![Rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/bigmaster959-new/coco-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![Reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/bigmaster959-new/coco-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

Entry for [The Coco Mademoiselle Copycat Perfume Recipe](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) on [make.fun](https://make.fun).

An original, inspired-by home recipe — "Morning in Paris" — built from the fragrance's public notes: Sicilian orange and bergamot FCF on top, May rose, jasmine and lychee in the heart, and patchouli, vetiver, vanilla and white musk at the base. It makes 10 ml of eau de parfum at about 20% oils (40 drops in 8 ml perfumer's alcohol), with a two-week maceration, a cloudy-batch fix, a too-sharp adjustment, and patch-test / phototoxicity safety notes.

`main.py` (Python standard library only) writes the recipe to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), validating it first against the competition gate: UTF-8, 1–800 characters, not only white space, and containing every required note. It re-reads the file to confirm the write and exits non-zero on any failure.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
