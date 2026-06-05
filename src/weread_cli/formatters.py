"""Output formatters: json, table, csv."""
import csv
import io
import json
import sys

from rich.console import Console
from rich.table import Table


console = Console()


def emit_json(data):
    print(json.dumps(data, ensure_ascii=False, indent=2))


def emit_table(data, title=""):
    if isinstance(data, dict):
        # dict -> 2-column table
        table = Table(title=title or "")
        table.add_column("Key", style="cyan", no_wrap=True)
        table.add_column("Value")
        for k, v in data.items():
            table.add_row(str(k), json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else str(v))
        console.print(table)
        return

    if not isinstance(data, list) or not data:
        console.print("No data.")
        return

    # list of dicts -> column table
    columns = list(data[0].keys())
    table = Table(title=title or "")
    for c in columns:
        table.add_column(c, overflow="fold")
    for row in data:
        table.add_row(*[str(row.get(c, ""))[:80] for c in columns])
    console.print(table)


def emit_csv(data):
    if isinstance(data, dict):
        # turn into list of {key, value}
        data = [{"key": k, "value": json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v}
                for k, v in data.items()]

    if not data:
        return

    columns = list(data[0].keys())
    writer = csv.DictWriter(sys.stdout, fieldnames=columns)
    writer.writeheader()
    for row in data:
        writer.writerow({k: row.get(k, "") for k in columns})


def emit(data, fmt="table", title=""):
    if fmt == "json":
        emit_json(data)
    elif fmt == "csv":
        emit_csv(data)
    else:
        emit_table(data, title=title)
