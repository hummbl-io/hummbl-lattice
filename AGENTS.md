# AGENTS.md — hummbl-lattice

## Project

**hummbl-lattice** — Domain-specific reasoning operator lattices: validation, rating, and cohort tooling for the Domain120 framework. Python (stdlib-only) primary, published to PyPI as `hummbl-lattice`.

## Scope

- In scope: Lattice data models (Lattice, LatticeOperator, CompositionMatrix), lattice validator (11 ratification checks), Fleiss' kappa calculator (Severe Test 2), CLI (`hummbl-lattice validate/kappa/info`), 6-family taxonomy (P/IN/CO/DE/RE/SY)
- Out of scope: Base120 canonical registry (lives in `base120` repo), governance primitives (lives in `hummbl-governance`), runtime agent execution

## Setup

```bash
git clone https://github.com/hummbl-dev/hummbl-lattice.git && cd hummbl-lattice
python -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
```

## Testing

```bash
python -m pytest tests/ -v
```

39 tests. Test extras: `pytest>=8.3.4`, `ruff>=0.4`.

## Conventions

- Python 3.11+ required
- Zero third-party runtime dependencies (stdlib only)
- Each lattice operator has: code, name, family, definition, base120_ancestor, status
- Canonical serialization: JSON with SHA-256 hash (sort_keys=True, ensure_ascii=False)
- Commit format: Conventional Commits
- Branch naming: `type/agent/short-desc`
- Apache 2.0 license

## CLI

```bash
hummbl-lattice validate <lattice.json>
hummbl-lattice kappa <ratings.csv>
hummbl-lattice info <lattice.json>
```

## CI

GitHub Actions to be added. Local validation: `python -m pytest tests/ -v`.
