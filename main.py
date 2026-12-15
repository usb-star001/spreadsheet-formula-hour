"""Write the bank-vs-ledger formula guide to /output/entry.txt.

The guide's formula, =FILTER(A2:B,(A2:A<>"")*(COUNTIFS(D2:D,A2:A,E2:E,B2:B)=0)),
lists bank rows whose Ref+Amount pair is absent from the ledger. The text
below is fixed and deterministic: 950 characters, inside the 1-1000 gate.
"""

import os

TEXT = """Bank-vs-Ledger Missing Rows (Google Sheets)
Paste in G2:
=FILTER(A2:B,(A2:A<>"")*(COUNTIFS(D2:D,A2:A,E2:E,B2:B)=0))
Bank in A2:B (Ref, Amount), ledger in D2:E. Lists bank rows whose Ref+Amount pair is absent from the ledger.
Example
Bank: INV-101|120, INV-102|75, INV-103|240, INV-104|60
Ledger: INV-101|120, INV-103|240, INV-104|65
Returns:
INV-102|75
INV-104|60
INV-104 is caught by amount (60 vs 65), not just ref.
Use it at month-end: paste a 500-row bank export beside the ledger and get the unmatched list in one cell, instead of an hour of line-by-line eyeballing.
Fixes:
- #N/A = nothing missing: wrap it, =IFERROR(formula,"All matched").
- #REF! = blocked spill: clear G3:G below G2.
- Amounts as text ($75) never match ledger numbers: Format > Number on both columns.
- Open ranges only (A2:A, not A2:A100), or new rows slip past.
- Same pair twice in bank, once in ledger, passes twice: dedupe first; this finds missing pairs, not copies.
"""

def main():
    # Gate guard: the sealed scorer accepts 1-1000 UTF-8 characters.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit(f"entry text out of gate: {len(TEXT)} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
