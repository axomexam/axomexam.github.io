"""Batch 948 option glosses, merged from the two part modules."""
import glob
import importlib.util

MAP = {}
GLOSS = {}


def _merge():
    for path in sorted(glob.glob('audit/o948_*.py')):
        spec = importlib.util.spec_from_file_location('o948_' + path.split('_')[-1][:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        GLOSS.update(mod.O)


_merge()
