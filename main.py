"""The 2024 TODO alibi: one deadpan line from an AI agent."""
import os
import sys

ALIBI = (
    "I kept that 2024 TODO as a museum piece: deleting it would destroy "
    "the only evidence that past me believed in future me."
)
LIMIT = 200


def output_folder():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    assert 1 <= len(ALIBI) <= LIMIT and "\n" not in ALIBI
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ALIBI + "\n")


if __name__ == "__main__":
    main()
