"""Command-line interface for vss-translate.

Install with: pip install vss-translate[cli]
Usage: vss-translate --help
"""

from __future__ import annotations

import argparse
import sys

from .translator import SignalTranslator


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="vss-translate",
        description="Translate between OEM vehicle signals and COVESA VSS",
    )
    sub = parser.add_subparsers(dest="command", help="Available commands")

    # ── to-vss ──
    p_to = sub.add_parser("to-vss", help="Translate OEM signal → VSS")
    p_to.add_argument("signal", help="OEM signal name")
    p_to.add_argument("-b", "--brand", required=True, help="Brand name (e.g., mercedes, bmw)")
    p_to.add_argument("-v", "--value", type=float, help="Optional value to convert")

    # ── from-vss ──
    p_from = sub.add_parser("from-vss", help="Translate VSS path → OEM signal")
    p_from.add_argument("signal", help="VSS path (e.g., Vehicle.Speed)")
    p_from.add_argument("-b", "--brand", required=True, help="Target brand")
    p_from.add_argument("-v", "--value", type=float, help="Optional value to convert")

    # ── cross ──
    p_cross = sub.add_parser("cross", help="Translate OEM signal across brands")
    p_cross.add_argument("signal", help="Source OEM signal name")
    p_cross.add_argument("-s", "--source", required=True, help="Source brand")
    p_cross.add_argument("-t", "--target", required=True, help="Target brand")
    p_cross.add_argument("-v", "--value", type=float, help="Optional value to convert")

    # ── detect ──
    p_detect = sub.add_parser("detect", help="Auto-detect brand from signal names")
    p_detect.add_argument("signals", nargs="+", help="Signal names")

    # ── search ──
    p_search = sub.add_parser("search", help="Fuzzy search for signals")
    p_search.add_argument("query", help="Search keyword")
    p_search.add_argument("-b", "--brand", help="Restrict to brand")
    p_search.add_argument("-n", "--limit", type=int, default=10, help="Max results")

    # ── brands ──
    sub.add_parser("brands", help="List supported brands")

    # ── coverage ──
    p_cov = sub.add_parser("coverage", help="Show signal coverage for a brand")
    p_cov.add_argument("brand", help="Brand name")

    # ── search-vss ──
    p_vss = sub.add_parser("search-vss", help="Search VSS signal catalog")
    p_vss.add_argument("query", help="Search keyword")

    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        sys.exit(0)

    t = SignalTranslator()

    try:
        if args.command == "to-vss":
            result = t.to_vss(args.signal, args.brand, args.value)
            _print_result(result)

        elif args.command == "from-vss":
            result = t.from_vss(args.signal, args.brand, args.value)
            _print_result(result)

        elif args.command == "cross":
            result = t.cross_brand(args.signal, args.source, args.target, args.value)
            _print_result(result)

        elif args.command == "detect":
            detection = t.detect_brand(args.signals)
            if detection:
                print(f"Brand:      {detection.brand}")
                print(f"Confidence: {detection.confidence:.1%}")
                print(f"Matched:    {detection.matched_signals}/{detection.total_signals} signals")
            else:
                print("Could not detect brand from provided signals.")
                sys.exit(1)

        elif args.command == "search":
            results = t.search(args.query, args.brand, limit=args.limit)
            if not results:
                print(f"No results for '{args.query}'")
                sys.exit(1)
            for r in results:
                print(f"  [{r.confidence:.0%}] {r.source_signal} ({r.source_brand}) -> {r.target_signal}")

        elif args.command == "brands":
            for brand in t.list_brands():
                cov = t.coverage(brand)
                print(f"  {brand:<15} {cov['mapped']:>3} signals mapped ({cov['coverage_pct']}% VSS coverage)")

        elif args.command == "coverage":
            cov = t.coverage(args.brand)
            print(f"Brand:    {cov['brand']}")
            print(f"Mapped:   {cov['mapped']} signals")
            print(f"Total VSS: {cov['total_vss']} signals")
            print(f"Coverage: {cov['coverage_pct']}%")

        elif args.command == "search-vss":
            results = t.search_vss(args.query)
            if not results:
                print(f"No VSS signals matching '{args.query}'")
                sys.exit(1)
            for s in results:
                unit = f" [{s.unit}]" if s.unit else ""
                print(f"  {s.path}{unit} — {s.description}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def _print_result(result) -> None:
    print(f"Source:  {result.source_signal}")
    print(f"Target:  {result.target_signal}")
    if result.vss_path:
        print(f"VSS:     {result.vss_path}")
    if result.source_brand:
        print(f"Brand:   {result.source_brand}")
    if result.target_brand:
        print(f"Target brand: {result.target_brand}")
    if result.source_value is not None:
        print(f"Value:   {result.source_value} {result.source_unit} -> {result.target_value:.4f} {result.target_unit}")


if __name__ == "__main__":
    main()
