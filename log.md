# PC-000199 · Reproduction log

2026-12-13 · CPython 3.13.13 · mpmath 1.3.0 for independent interval replay.
Inputs: the task's `tests/verifier/statement.md`, `records.json` and `check.py`.

1. Compared pressure histories at fixed target and fixed first index. Bracketed
   the second-knot causality root and verified the remaining cuts at both
   continuous extrema.
2. Verified the two finite-decimal depth witnesses, then evaluated all 49
   allocations. The minimizing allocation `(24, 24)` exceeds 5.187274 by more
   than 0.00000007228 before upward rounding.
3. Generated a 1,262-byte tree with 493 nodes and depth 46. No third-index
   split was needed. Rational midpoint replay certified all 247 leaves.
4. Unmodified official replay retained 112 leaves, returning L3, width
   3.387275 versus 4.4. The original stdout is `check_output.txt`.

SHA-256:

```text
61a58fd8baa76124946f0e6da16150d31a2d5670f713fa7ffe92bb68aec93928  check.py
9cf150c5ca95fb20ff36dd8e4a5d4012750eb2331a54c37bafcf4c0be3f10a0b  records.json
3445369796c0ee50b5697b35919c8889d01f1ceaf8bc05afff02fb269e5d29c0  submission/certificate.json
```
