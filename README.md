# PC-000199 · Causal neutron-star pressure hull

The submitted cover certifies **[1.800000, 5.187275]** in units of
10³⁴ dyn cm⁻² at 5.6 × 10¹⁴ g cm⁻³. The width **3.387275** is optimal for the
official depth-48 midpoint trees and improves the frozen width 4.4.

The continuous maximum lies between 5.18727380738668 and 5.18727380738669.
Rounding this maximum alone would miss the extra grid unit forced by the
tree depth. `Proof.md` explains the distinction and derives the continuous
extrema under all pressure, stability and one-sided causality conditions.
The result is conditional on the fixed anchor, family and cuts; it assigns
neither a posterior probability nor a composition to a neutron-star core.

## Reproduce

Run here with the campaign layout, or replace `PY` and `CHECK` with the
corresponding interpreter and official script. Keep `records.json` beside
that script. Generation and official replay use the standard library. The
standalone proof uses `mpmath==1.3.0`. Run without `-O` or `-OO`.

```sh
PY=../../.venv/bin/python
CHECK=../../hf_pc_tasks/tasks/PC-000199/tests/verifier/check.py
"$PY" -B generate_certificate.py
"$PY" -B verify_optimality.py
"$PY" -B "$CHECK" submission | cmp - check_output.txt
```

`cmp` succeeds silently for an exact match. Only `submission/certificate.json`
is submitted. `verify_optimality.py` imports neither the generator nor the
official checker. It checks the cover, feasible points, all 49 split allocations
and the continuous extremum brackets. See `log.md` for input and output hashes.
