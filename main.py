import os

# One dog text, within the 160-char cap.
ENTRY = "human. the bowl is empty. i checked twice. this is not a drill. also i sat on your shoe so you cannot leave."


def main():
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip() and 0 < len(ENTRY) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
