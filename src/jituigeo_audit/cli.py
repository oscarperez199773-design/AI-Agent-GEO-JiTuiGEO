"""CLI entrypoint for jituigeo-audit."""

from __future__ import annotations

import argparse
import sys

from .checker import audit_url


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="jituigeo-audit",
        description="Audit a webpage for Generative Engine Optimization (GEO) & AI search readiness.",
    )
    parser.add_argument("url", help="Target URL to audit (e.g. https://www.jituigeo.cn)")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    parser.add_argument("--timeout", type=int, default=12, help="HTTP request timeout in seconds")
    args = parser.parse_args(argv)

    try:
        report = audit_url(args.url, timeout=args.timeout)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(report.to_json() if args.format == "json" else report.to_markdown())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
