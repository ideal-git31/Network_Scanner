import argparse
from sys import argv, exit, stderr
import sys
from src.net_scan import NetworkScanner

def main():
    parser = argparse.ArgumentParser(
        description="Network Scanner TOOL using Scapy Library"
    )
    parser.add_argument("--h",
        "--hosts",
        dest="hosts",
        nargs="+",
        help="Specify target IP's or range of IP's"
        )
    args = parser.parse_args()

    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(0)

    NetworkScanner(args.hosts)

if __name__ == "__main__":
    main()     