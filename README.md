# Systematic Trading (Robert Carver), built from scratch

Learning Carver's *Systematic Trading* by implementing it in Python:
trading rules → forecasts → combined forecast → volatility targeting →
position sizing → portfolio, with costs. See [docs/APPROACH.md](docs/APPROACH.md).

## Setup (Python 3.11+)

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .                   # makes `import src` work everywhere
pytest                             # 3 smoke tests should pass
```

To use the venv in Jupyter: `python -m ipykernel install --user --name carver`,
then pick the "carver" kernel.

## Layout

| Path | What lives there |
|---|---|
| `data/raw/` | Downloaded prices, untouched (not committed) |
| `data/processed/` | Cleaned series (not committed) |
| `src/` | Logic modules (`data.py`, `vol.py`, `rules.py`, ...) |
| `notebooks/` | Exploration; working code moves into `src/` |
| `tests/` | pytest checks for key calculations |
| `research_log.md` | Every experiment, its split, and the running trial count |
