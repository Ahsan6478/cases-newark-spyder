"""CLI entry point for the Newark tax scraper.

Usage::

    python -m newark_spyder [--start 1] [--end 6078] [--threads 10] [--output output]
"""

import argparse
import logging
import sys

from newark_spyder.config import DEFAULT_THREADS, MAX_THREAD_CAP, TOTAL_PAGES
from newark_spyder.runner import run_scraper


