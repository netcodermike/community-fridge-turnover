from collections import defaultdict, deque

def analyze(data):
    events = data["events"]
    if not isinstance(events, list):
        raise ValueError("Supply a list of events")
    batches = defaultdict(deque)
    counts = defaultdict(lambda: {"served": 0, "unmet": 0})
    for action, item, amount in events:
        if action not in {"in", "out"} or not isinstance(item, str) or not item.strip() or type(amount) is not int or amount <= 0:
            raise ValueError("Each event needs in/out, an item name and a positive integer quantity")
        stock = batches[item]
        record = counts[item]
        if action == "in":
            stock.append(amount)
            continue
        demand = amount
        while demand and stock:
            fill = min(demand, stock[0])
            stock[0] -= fill
            demand -= fill
            if not stock[0]:
                stock.popleft()
        record["served"] += amount - demand
        record["unmet"] += demand
    return {
        "unmet_by_item": {item: row["unmet"] for item, row in counts.items() if row["unmet"]},
        "items": {item: {"remaining":sum(batches[item]), **counts[item]} for item in sorted(batches)},
        "remaining_batches": {item: list(batches[item]) for item in sorted(batches)},
    }

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
