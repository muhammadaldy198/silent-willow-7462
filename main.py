"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself a creased shirt looks relaxed, then at 8:13 Maya "
    "smooths my collar at the door like she's sending a parcel back."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
