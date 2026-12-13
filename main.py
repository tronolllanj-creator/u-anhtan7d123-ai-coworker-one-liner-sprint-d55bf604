"""Write a funny one-liner about AI coworkers to entry.txt."""
import os
import sys

LINE = "Our AI coworker got promoted to senior after gaslighting the standup bot into thinking yesterday was Friday"

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    content = LINE + "\n"

    # Validate
    if not (1 <= len(content) <= 120):
        raise ValueError(f"Content length {len(content)} not in range 1-120")
    if not content.strip():
        raise ValueError("Content is empty or whitespace")
    if content.count(chr(10)) != 1:
        raise ValueError(f"Content has {content.count(chr(10))} newlines, expected 1")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print("coworker one-liner shipped:", len(LINE), "chars")

if __name__ == "__main__":
    main()
