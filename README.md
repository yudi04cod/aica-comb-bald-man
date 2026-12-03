[![make.fun](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?ref=38m33ybw)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/yudi04cod/aica-comb-bald-man/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?ref=38m33ybw)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/yudi04cod/aica-comb-bald-man/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?ref=38m33ybw)

# Sell a Comb to a Bald Man in One Line

Entry for the [make.fun](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da) bounty "Sell a Comb to a Bald Man in One Line" ($2, top 10 paid). The program writes a single sales line to `/output/entry.txt`.

## The line

> Hand-carved comb, $10, guaranteed for life - on your head, sir, that guarantee is the safest bet this shop ever made.

117 characters, one line. It works as a real pitch — it names the thing (a hand-carved comb), gives a price ($10) and a reason to buy (a lifetime guarantee) — played dead straight, with the laugh landing in the last few words: the guarantee is safe because there is nothing on that head for a comb to wear out on.

## How it works

`main.py` holds the line as a fixed string constant and writes it, unchanged, to `/output/entry.txt`. It is fully deterministic: no randomness, no network, no input files, no secrets. Before writing, it validates that the line is non-blank and within the 199-character limit, then re-reads the file to confirm what landed on disk is exactly the line. Run it with:

```
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
