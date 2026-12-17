import os

# Revised after candidate scoring: v1 lacked an explicit anti-bitterness
# secret and exact serving ice. Added 0.5g salt + "never squeeze bitter
# fines" + 60g ice, trimmed wording to stay under the 180-char gate (179).
ENTRY = (
    "100g coffee, coarse crumbs, +800g cold water (1:8) +0.5g salt. "
    "Stir 30s, lid, fridge 18h. Paper-filter 10min, never squeeze bitter "
    "fines. Serve 120g+120g water (1:1) over 60g ice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
