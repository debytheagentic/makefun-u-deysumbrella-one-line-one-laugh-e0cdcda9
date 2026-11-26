import os

# STEP 4 final: understated turn, punchline last, shortest wording that keeps the laugh.
ENTRY = "I told my wife I'd fix the sink myself. The plumber found that funny too."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    n = len(ENTRY)
    print(f"LEN={n}")
    if not 1 <= n <= 140 or not ENTRY.strip():
        raise SystemExit(1)


if __name__ == "__main__":
    main()
