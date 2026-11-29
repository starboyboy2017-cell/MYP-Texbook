# -*- coding: utf-8 -*-
"""Loads plan_data.py (LEVELS) from build/."""
import sys, os, importlib
_build = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _build)
import plan_data
LEVELS = plan_data.LEVELS
