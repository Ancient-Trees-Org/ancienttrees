"""Loaded by Python itself before any script, in the workflows only: they put
this folder on PYTHONPATH so no address reaches a public log (log_safe.py)."""
import importlib.util
import os
import sys

_here = os.path.dirname(os.path.abspath(__file__))
# Absolute from here on, so a script started from another folder has it too.
os.environ["PYTHONPATH"] = _here

_spec = importlib.util.spec_from_file_location(
    "log_safe", os.path.join(os.path.dirname(_here), "log_safe.py"))
log_safe = importlib.util.module_from_spec(_spec)
sys.modules["log_safe"] = log_safe
_spec.loader.exec_module(log_safe)
log_safe.install()

# Python loads only the first sitecustomize it finds; the machine's own
# (Homebrew has one) still runs.
for _p in sys.path:
    _f = os.path.join(_p or ".", "sitecustomize.py")
    if os.path.isfile(_f) and os.path.dirname(os.path.abspath(_f)) != _here:
        with open(_f, encoding="utf-8") as _fh:
            exec(compile(_fh.read(), _f, "exec"), {"__name__": "sitecustomize", "__file__": _f})
        break
