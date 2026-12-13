"""Expose the named calibration suite to standard unittest discovery."""

from .evaluator_adversarial_tests import EvaluatorAdversarialTests

__all__ = ["EvaluatorAdversarialTests"]
