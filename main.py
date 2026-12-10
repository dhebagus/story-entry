import os

LINE = (
    "When the wildfire took 214 houses in Cedar Falls, Rosa threw her "
    "mother's wedding dress into the last car out, then sprinted back for "
    "the dog \u2014 and the road closed behind them both."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
