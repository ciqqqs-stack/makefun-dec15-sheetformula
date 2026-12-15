import os

ENTRY = """UNPIVOT COMMA LISTS (Excel 365; paste in D2, it spills):
=LET(d,FILTER(A2:B1000,B2:B1000<>""),n,INDEX(d,,1),t,INDEX(d,,2),DROP(REDUCE("",SEQUENCE(ROWS(n)),LAMBDA(a,i,LET(s,TRIM(TEXTSPLIT(INDEX(t,i),",")),VSTACK(a,HSTACK(EXPAND(INDEX(n,i),COLUMNS(s),,INDEX(n,i)),TRANSPOSE(s)))))),1))
Example, A:B in -> D:E out:
Ana|red, blue   Ana|red
Ben|green   ->  Ana|blue
Cy|red, gold    Ben|green
                Cy|red
                Cy|gold
When: exports cram tags/skills/items into one cell per person or order, but pivots and counts need one row per tag. Replaces an hour of copy-pasting lists down hundreds of rows; add data and it re-spills, ready to COUNTIF or pivot.
Checklist:
• #SPILL!: clear cells below/right of D2.
• #NAME?: needs Microsoft 365 (TEXTSPLIT/REDUCE/VSTACK); older Excel/Sheets lack them.
• Semicolon lists: change "," in TEXTSPLIT to ";".
• Blank tag rows auto-skip; blank names don't — fill column A first.
• Spaces trimmed; duplicates kept; avoid trailing commas (blank tag).
"""


def main() -> None:
    # Gate is 1-1000 characters; fail loudly rather than emit an invalid entry.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
