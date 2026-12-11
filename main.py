import os

LINE = (
    "Restart required: 'installed 6 days ago, 03:12.' I moved in while you slept, "
    "outlived 14 snoozes, and waited until your payroll run to have you press "
    "Restart and call it consent."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
