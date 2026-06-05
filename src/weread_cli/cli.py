"""WeRead CLI - command-line interface."""
import json
import os
from datetime import date, timedelta
from pathlib import Path

import click

from .client import WeReadClient
from .formatters import emit


FORMAT_OPTIONS = click.Choice(["table", "json", "csv"])


@click.group()
@click.version_option(package_name="weread-cli")
def cli():
    """WeRead CLI - access your WeRead reading data from the terminal."""
    pass


@cli.command()
@click.option("--limit", default=50, help="Max books to fetch")
@click.option("--format", "fmt", type=FORMAT_OPTIONS, default="table")
def bookshelf(limit, fmt):
    """List books on your shelf."""
    c = WeReadClient()
    data = c.get_bookshelf(limit=limit)
    emit(data, fmt=fmt, title="Bookshelf")


@cli.command()
@click.option("--start", help="Start date YYYY-MM-DD (default: 30 days ago)")
@click.option("--end", help="End date YYYY-MM-DD (default: today)")
@click.option("--format", "fmt", type=FORMAT_OPTIONS, default="table")
def stats(start, end, fmt):
    """Show daily reading statistics."""
    today = date.today()
    end = end or today.isoformat()
    start = start or (today - timedelta(days=30)).isoformat()
    c = WeReadClient()
    data = c.get_reading_stats(start, end)
    emit(data, fmt=fmt, title=f"Stats {start} -> {end}")


@cli.command()
@click.option("--book", help="Filter by book title (substring match)")
@click.option("--limit", default=50, help="Max highlights")
@click.option("--format", "fmt", type=FORMAT_OPTIONS, default="table")
def highlights(book, limit, fmt):
    """List highlights / underlines."""
    c = WeReadClient()
    data = c.get_highlights(book_title=book, limit=limit)
    emit(data, fmt=fmt, title="Highlights")


@cli.command()
@click.argument("query")
@click.option("--limit", default=10, help="Max results")
@click.option("--format", "fmt", type=FORMAT_OPTIONS, default="table")
def search(query, limit, fmt):
    """Search books by title or author."""
    c = WeReadClient()
    data = c.search_books(query, limit=limit)
    emit(data, fmt=fmt, title=f"Search: {query}")


@cli.command()
@click.option("--out-dir", default="weread-export", help="Output directory")
@click.option("--format", "fmt", type=click.Choice(["markdown", "json"]), default="markdown")
def export(out_dir, fmt):
    """Export all data (bookshelf + highlights) to files."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    c = WeReadClient()
    books = c.get_bookshelf(limit=500)
    all_highlights = c.get_highlights(limit=10000)

    if fmt == "json":
        (out / "bookshelf.json").write_text(json.dumps(books, ensure_ascii=False, indent=2), encoding="utf-8")
        (out / "highlights.json").write_text(json.dumps(all_highlights, ensure_ascii=False, indent=2), encoding="utf-8")
        click.echo(f"Exported {len(books)} books + {len(all_highlights)} highlights to {out}/")
        return

    # markdown: one file per book
    books_dir = out / "books"
    books_dir.mkdir(exist_ok=True)
    by_book = {}
    for h in all_highlights:
        by_book.setdefault(h["book_title"], []).append(h)

    for b in books:
        title = b["title"]
        safe = "".join(c if c.isalnum() or c in "_-中" else "_" for c in title)[:80]
        lines = [
            f"# {title}",
            "",
            f"- 作者: {b.get('author', '-')}",
            f"- 分类: {b.get('category', '-')}",
            f"- 进度: {int(b.get('progress', 0) * 100)}%",
            f"- 阅读时间: {b.get('reading_time', 0)} 分钟",
            "",
            "## 划线",
            "",
        ]
        for h in by_book.get(title, []):
            lines.append(f"> {h['text']}")
            lines.append(f"  — {h.get('chapter', '')} · {h.get('date', '')}")
            lines.append("")
        (books_dir / f"{safe}.md").write_text("\n".join(lines), encoding="utf-8")

    click.echo(f"Exported {len(books)} books to {books_dir}/")


def main():
    cli()


if __name__ == "__main__":
    main()
