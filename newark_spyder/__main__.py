"""CLI entry point for the Newark tax scraper.

Usage::

    python -m newark_spyder [--start 1] [--end 6078] [--threads 10] [--output output]
"""

import argparse
import logging
import sys

from newark_spyder.config import DEFAULT_THREADS, MAX_THREAD_CAP, TOTAL_PAGES
from newark_spyder.runner import run_scraper


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("newark_spyder.log"),
        ],
    )

    parser = argparse.ArgumentParser(description="Newark NJ property tax scraper")
    parser.add_argument("--start", type=int, default=1, help="Start page number")
    parser.add_argument("--end", type=int, default=TOTAL_PAGES, help="End page number")
    parser.add_argument("--threads", type=int, default=DEFAULT_THREADS, help="Number of thread groups")
    parser.add_argument("--max-workers", type=int, default=MAX_THREAD_CAP, help="Max concurrent threads")
    parser.add_argument("--output", type=str, default="output", help="Output directory")
    parser.add_argument("--cookie", type=str, default="", help="Session cookie override")
    args = parser.parse_args()

    run_scraper(
        start_page=args.start,
        end_page=args.end,
        num_threads=args.threads,
        max_workers=args.max_workers,
        output_dir=args.output,
    )


if __name__ == "__main__":
    main()
