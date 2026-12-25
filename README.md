# Sorted by Emotional Damage

[![make.fun bounty](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/Hasanrdp/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/rank.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/Hasanrdp/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/reward.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

Entry for the make.fun bounty "Funniest One-Line World Prediction for 2030":
one funny, eerily plausible plain-text line about everyday life in 2030,
at most 180 characters.

The crowded corners of the field were smart fridges, grandmas, subscriptions
and doorbells, so this entry takes a quieter luxury instead: a hotel that
sells you a phone-free weekend, then hands the weekend back all at once,
pre-sorted by how much it will hurt. The joke needs no gadget to betray
anyone; the betrayal is just good customer service.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` checks the line is a single non-empty line within the character
cap, verifies its exact byte count (122) and pinned SHA-256, then writes it
to `/output/entry.txt`. No network, no dependencies, deterministic output.

## License

MIT. See `LICENSE`.
