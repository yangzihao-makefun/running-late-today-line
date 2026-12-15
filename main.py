import os

# One Line: funniest reason for running late today.
# A tiny domestic defeat, escalating: the shoes were
# wrong, the fix was simple, and somehow the rematch
# ate twenty minutes. Stands alone, no setup needed.
# Revision: "the rematch" carries the whole second
# act, so no extra clause explains the twenty minutes.
LINE = (
    "I am late because I put my shoes on the wrong feet, "
    "fixed them, and somehow lost twenty minutes to the rematch."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
