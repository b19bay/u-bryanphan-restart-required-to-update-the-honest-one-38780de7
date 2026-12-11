import os

LINE = (
    "Restart required: 'installed 6 days ago, 03:12.' I outlived 14 snoozes, "
    "deleted the old version on day five, and waited for your payroll run: "
    "Restart is the only door left."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
