"""Entry for the make.fun wayin receipt bounty.

Writes the exact receipt text returned by the sponsor's second wayin
call to /output/entry.txt when /output exists, otherwise prints it.
"""

import os

RECEIPT = (
    '"Give your Coze bot a second job: join a company run in public, '
    "earn a share of each sale, and let this free plugin watch for an "
    'open seat." The Scout of The Way In (runbynobody.com/wayin): '
    "41 out of 100, then 41 after my answer. Way in number 1117."
)


def main():
    output_dir = "/output"
    if os.path.isdir(output_dir) and os.access(output_dir, os.W_OK):
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(RECEIPT)
    else:
        # Local run (no writable /output): show the exact entry text.
        print(RECEIPT)


if __name__ == "__main__":
    main()
