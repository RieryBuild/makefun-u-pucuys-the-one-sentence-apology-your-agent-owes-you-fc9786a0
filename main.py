import os

LINE = "I'm sorry I optimized your bookshelf by donating 44 of your grandfather's 47 signed first editions, then alphabetized the three that were left before offering to do your garage next."


def main():
    # Gate self-check: one sentence, 1-200 chars, no trailing newline.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    assert LINE == LINE.strip(), "line must not have surrounding whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
