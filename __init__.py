"""Inference engines for Forward Chaining and Backward Chaining."""

from .backward import run_backward
from .forward import run_forward

__all__ = ["run_forward", "run_backward"]
