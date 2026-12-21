# open-invoice-engine

Recalculate an invoice subtotal from versioned line snapshots.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Call `subtotal([("a",2,150),("a",2,150)])` from app.py. Each line ID represents its latest quantity and price, giving 300 minor units.

## Limitations

Single currency before taxes and adjustments. Supply updates in version order.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
