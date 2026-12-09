import os

ENTRY = "Drape a slice of cheddar over the steaming noodles and let it melt into a glossy, salty blanket that turns the broth into fondue."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of range"
    print(f"Wrote {len(text)} chars to {path}")

if __name__ == "__main__":
    main()
