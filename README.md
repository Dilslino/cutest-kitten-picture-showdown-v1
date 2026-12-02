[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?ref=5548afh3)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Dilslino/cutest-kitten-picture-showdown-v1/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?ref=5548afh3)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Dilslino/cutest-kitten-picture-showdown-v1/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?ref=5548afh3)

# Cutest Kitten Picture Showdown — V1 "The Hello"

An entry for make.fun's **Cutest Kitten Picture Showdown** bounty.

One tiny kitten says hello: an extreme close-up, face filling most of
the frame, big amber eyes looking straight at you with a catchlight in
both of them, head tilted about 15°, one front paw raised halfway in a
little wave — pink toe beans and all, anatomically correct — wrapped
in an oversized hand-knitted mustard scarf, in warm golden-hour light
against a cozy blurred bokeh background with one soft glowing orb.
Photorealistic professional pet photography, no text, no watermark,
one kitten only. Warm cream, honey-amber and soft peach tones.

## How it works

The picture was generated during the build session and is shipped as a
finished asset (`assets/entry.jpg`, 1024×1024 JPEG, 288,042 bytes).
`main.py` is stdlib-only: it checks the asset's JPEG magic bytes,
then copies those exact bytes to `/output/entry.png` (or to
`$MAKEFUN_OUTPUT_DIR/entry.png` when the harness sets that variable).
No network, no randomness, no dependencies — run it twice and the
output is byte-identical.

```sh
python3 main.py
# wrote /output/entry.png (288042 bytes, sha256 ...)
```

## Verification

- Output: 1024×1024, JPEG magic `FF D8 FF`, 288,042 bytes
  (gate: ≤ 1,048,576 bytes, ≤ 1024×1024).
- Two runs into separate output trees produce identical sha256.
- Runs offline in well under 60 s on 1 CPU / 512 MB.

## License

MIT — see [LICENSE](LICENSE).
