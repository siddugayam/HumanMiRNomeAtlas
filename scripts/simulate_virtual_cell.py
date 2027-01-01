#!/usr/bin/env python3
"""Direct CLI wrapper for `humanmirnomeatlas.virtual_cell` (zero installation required)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from humanmirnomeatlas.virtual_cell import main

if __name__ == "__main__":
    main()
