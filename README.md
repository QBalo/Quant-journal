# Quant Journal · @DeniBalogun

Python experiments in probability, statistics, portfolio risk, market microstructure and derivatives.

Each episode has a numbered folder under episodes/ with a runnable Python example.

## 01 · Why did the hedge slip?

[Open hedge.py](episodes/001-gamma/hedge.py) or run from the repository root with Python 3.9 or later. No packages required.

    python episodes/001-gamma/hedge.py

One long call covers 100 shares. We start short 50 shares at $100. Each row starts from that same hedge. Positive trades buy shares and negative trades sell them.

| Stock | Call delta | Net shares before trade | Trade |
|---|---:|---:|---|
| $98 | 0.40 | −10 | Buy 10 |
| $100 | 0.50 | 0 | Hold |
| $102 | 0.60 | +10 | Sell 10 |

Try changing the prices in the loop. Gamma is fixed at 0.05 per dollar for this small illustrative range. Real gamma varies. Ignore time, volatility changes and trading costs. This measures local price sensitivity, not profit or loss. Educational example only.
