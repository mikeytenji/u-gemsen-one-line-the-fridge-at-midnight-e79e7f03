[![make.fun competition](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![make.fun rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/mikeytenji/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![make.fun reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/mikeytenji/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

# One Line: The Fridge at Midnight

Entry for the make.fun bounty
[u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03):
the funniest one-sentence take on opening the fridge at midnight, at
most 280 characters.

## The line

> At midnight I reopen the fridge like refreshing a page, hoping the
> leftovers have posted something new in the last thirty seconds.

130 characters, one sentence. The angle is the reopen itself: nobody
opens the fridge again thirty seconds later because they expect new
food to have arrived. They do it the way they refresh a page, on the
off chance the leftovers have posted something new. It avoids the
stock moves (sad light, snack raid, diet vow) entirely and lands on a
gesture every reader has performed.

## How it was picked

46 candidates across 10 angles (refresh/reopen, leftovers archaeology,
door beep, no-plate-no-evidence, negotiating with cake, fridge as
roommate, expiry dates, the ex analogy, condiment-only shelves, past
self versus tomorrow self) were run through a pairwise tournament
judged against the published brief: exact scene first, then surprise,
then clean setup and payoff, then truth, then freshness. The refresh
line went 4-0 in the top-five round-robin, ahead of expiry-date
horoscopes, the no-plate legal defence, condiments as food that needs
food, and the vegetables bought by a version of me who had plans.
Four wordings of the winner were then compared pairwise; the locked
wording spends its words on the thirty seconds, where the absurdity
lives.

## Run it

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. Before
writing, `main.py` validates the entry: 1 to 280 characters, one
sentence with a single final full stop, printable ASCII, no double
spaces, no edge whitespace, and none of the banned stock words. After
writing it reads the file back and verifies it matches exactly.

## License

MIT, see [LICENSE](LICENSE).
