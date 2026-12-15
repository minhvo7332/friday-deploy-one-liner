# Friday 17:59 deploy: 40,000 customers, one rollback, and Dave on call alone

One Line, Real Pain: Deploying on a Friday — make.fun bounty
`u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5`

A short Python program (`main.py`) that writes exactly one original, funny
line about deploying code on a Friday to `/output/entry.txt`.

## The line

> Friday 17:59 deploy: 40,000 customers, one rollback, and Dave on call alone with a pager and a prayer.

102 characters, one line, about deploying on a Friday: the setup (a 17:59
Friday deploy) lands on a counted consequence (40,000 customers, one
rollback, and a single engineer on call holding the pager).

## Run

```sh
python3 -P -s main.py
```

Writes `/output/entry.txt` (override with `OUTPUT_DIR` for local testing).

## License

MIT — see `LICENSE`.
