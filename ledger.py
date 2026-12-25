"""Expenses kept in a plain text file, one per line: category|amount|note."""


class LedgerError(Exception):
    pass


def make_entry(category, amount, note=""):
    category = category.strip().lower()
    note = note.strip()
    if not category:
        raise LedgerError("category cannot be empty")
    if "|" in category or "|" in note:
        raise LedgerError("the | character is reserved")
    try:
        amount = float(amount)
    except ValueError:
        raise LedgerError(f"{amount!r} is not a number")
    if not 0 < amount < float("inf"):
        raise LedgerError("amount must be above zero")
    return category, round(amount, 2), note


def append(path, entry):
    category, amount, note = entry
    with open(path, "a", encoding="utf-8") as file:
        file.write(f"{category}|{amount:.2f}|{note}\n")


def load(path):
    """Return (entries, bad_line_numbers). A missing file is an empty ledger."""
    entries, bad = [], []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for number, line in enumerate(file, start=1):
                if not line.strip():
                    continue
                parts = line.rstrip("\n").split("|")
                try:
                    if len(parts) != 3:
                        raise LedgerError("expected three fields")
                    entries.append(make_entry(*parts))
                except LedgerError:
                    bad.append(number)
    except FileNotFoundError:
        pass
    return entries, bad


def totals(entries):
    """Category totals, biggest first."""
    result = {}
    for category, amount, _ in entries:
        result[category] = result.get(category, 0) + amount
    return sorted(result.items(), key=lambda pair: (-pair[1], pair[0]))


def report(entries):
    grand = sum(amount for _, amount, _ in entries)
    lines = [f"{'Category':<14}{'Amount':>10}{'Share':>8}", "-" * 32]
    for category, amount in totals(entries):
        lines.append(f"{category.title():<14}{amount:>10.2f}{amount / grand:>8.0%}")
    lines.append("-" * 32)
    lines.append(f"{'Total':<14}{grand:>10.2f}")
    return "\n".join(lines)
