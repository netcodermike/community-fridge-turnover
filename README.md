# Community Fridge Turnover

Track donation usage in first-in-first-out order and identify any demand that available inventory could not meet.

![Sample run from Community Fridge Turnover](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Events are ordered arrivals or pickups with a positive quantity. Pickups use older batches first. Outstanding demand is reported without carrying it into later events.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.

## Report field `unmet_by_item`

List only items with unmet demand, preserving earlier shortages after restocking. Input files support UTF-8 with or without a byte order mark.
