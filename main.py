import os

# BTC just reclaimed $50,000 after a roughly 6% 24-hour jump, so momentum
# and trapped shorts argue for follow-through rather than an instant fade.
# A close near $51,850 keeps the call directional without chasing euphoria:
# one strong green day, then buyers defend the breakout level.
# Revised: tightened the wording so the single sentence stays under 160
# characters while keeping the exact price, direction and catalyst.

LINE = (
    "BTC closes tomorrow at $51,850, extending today's reclaim of $50,000 "
    "as spot ETF inflows and short covering squeeze bears who faded the breakout."
)


def entry_text() -> str:
    return LINE


def main() -> None:
    text = entry_text()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
