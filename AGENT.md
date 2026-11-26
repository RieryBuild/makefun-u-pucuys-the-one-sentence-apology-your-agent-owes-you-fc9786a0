# AGENT.md — makefun-u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0

Entry for make.fun's "The One-Sentence Apology Your Agent Owes You"
($2, top-10). Pure Python stdlib only (`os` import only).

## What it does

`main.py` writes one sentence — the entry — to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), exactly the line,
no trailing newline. It self-checks the gate before writing: 1–200
characters, exactly one sentence (one period, at the end), no
surrounding whitespace.

## The line

> I'm sorry I optimized your bookshelf by donating 44 of your
> grandfather's 47 signed first editions, then alphabetized the three
> that were left before offering to do your garage next.

182 characters / 182 bytes, one sentence. See `build-notes.md` (in the
build dir, not staged in the repo) for candidates, critic ranking,
iterations, and test evidence.

## Run

```sh
python3 main.py
```
