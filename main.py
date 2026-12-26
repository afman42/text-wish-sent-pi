import os

ENTRY_TEXT = "I saw you got the job and typed 'knew you would' three times, but after how we ended I didn't think I had the right to be proud of you out loud."


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


write_entry()
