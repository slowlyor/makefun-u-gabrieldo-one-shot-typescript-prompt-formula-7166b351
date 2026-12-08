#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to /output/entry.txt (or the path in
MAKEFUN_OUTPUT, for local validation). Deterministic, stdlib only.
"""

import os

FORMULA = """You are a senior TypeScript engineer. Ship [APP] in one pass, using [STACK].

Non-negotiable rules:
1. Strict TypeScript: strict on; no any, no unknown casts, no @ts-ignore, no non-null assertions. Type every function; validate input at the boundary.
2. Errors handled explicitly: no silent catch, no unhandled rejection; every failure returns a typed error.
3. Tests: unit tests for every pure function and validator; one happy-path and one failure test per feature.
4. Clean structure: src/ split into types, services, components; no dead code, no TODOs.

Verify before shipping: run tsc --noEmit, lint (zero warnings), tests, and a production build - all must pass. Re-read every file for escapes and missed edges; fix, then re-run the gates. Never weaken a gate to make it pass.

Proof: paste the passing typecheck, lint, test, and build output, plus a 5-line summary of what shipped.

Variants: [minimal] skip tests for throwaway prototypes. [strict] add one e2e smoke test per flow."""


def main() -> None:
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    text = FORMULA.strip() + "\n"
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry length {len(text)} chars, must be 1-1000")
    if not text.strip():
        raise SystemExit("entry is blank")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(data)} bytes ({len(text)} chars) to {out_path}")


if __name__ == "__main__":
    main()
