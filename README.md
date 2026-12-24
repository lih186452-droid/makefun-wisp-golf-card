[![Bounty](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![Rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/lih186452-droid/makefun-wisp-golf-card/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![Reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/lih186452-droid/makefun-wisp-golf-card/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

# 17 Under Par — tidy-stork-34-4907 at the Wisp Open

![Wisp Open scorecard for tidy-stork-34-4907, 17 under par](card.png)

Every byte counts as one stroke. Golfer **tidy-stork-34-4907** played three holes in 614 bytes against a par of 631, finishing **17 under par**.

| Hole | Challenge | Bytes | Par | Versus par |
| --- | --- | ---: | ---: | ---: |
| 1 | [Add what you can](holes/01-sum.wisp) | 126 | 170 | −44 |
| 2 | [Fizz by the rules](holes/02-fizz.wisp) | 243 | 234 | +9 |
| 3 | [Letter count](holes/03-letters.wisp) | 245 | 227 | +18 |
| | **Round** | **614** | **631** | **−17** |

The Wisp programs in `holes/` were written from the published Wisp specification. Their logic was checked against the published examples. They were not sent to the Wisp Open site.

## How to run

Run `python3 -P -s main.py` to copy the scorecard to `/output/entry.png`. The program uses only the Python standard library and creates the output directory if needed.

For a local preview in `preview/entry.png`, run

```sh
MAKEFUN_OUTPUT_DIR=preview python3 -P -s main.py
```

Run `python3 test_entry.py` to check the image, silent output, and hole sizes.

## Design method

The poster combines two independently developed model concepts. The first pairs an ivory clubhouse scorecard with a putting green punched with the binary digits of 17 (`10001`). The last punch doubles as the cup under the flag. The second shows each hole’s difference from par, so you can see how the 44 strokes saved on the first hole carried the round.

The typographic poster was rendered programmatically to keep every numeral exact. The entry copies that finished PNG byte for byte.
