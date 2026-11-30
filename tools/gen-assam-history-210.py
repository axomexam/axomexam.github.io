#!/usr/bin/env python3
"""Deprecated: the Assam History hub is now navigation-only.

Use `tools/gen-assam-history-six.py`, which writes the six 200-question child
banks.  This wrapper is kept so older notes and scripts do not fail.
"""

import runpy
from pathlib import Path

runpy.run_path(Path(__file__).with_name("gen-assam-history-six.py"), run_name="__main__")
