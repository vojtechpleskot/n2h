"""
configuration.py
================

This module defines dataclasses for the `hydra` package based structured
configuration management.
Type safety and schema validation is thus enforced.

Classes
-------
Config
    A dataclass representing the expected configuration schema.
"""

from dataclasses import dataclass, field
from typing import Optional, Any, Dict, List

@dataclass
class Config:
    """
    A dataclass representing the expected configuration schema.
    """

    test_file_name       : Optional[str] = field(default = "user.crschmid.44204951._000027.FTTFZmumutau.root")
    
