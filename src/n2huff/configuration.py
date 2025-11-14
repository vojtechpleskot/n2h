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
class DiscVarConfig:
    """
    A dataclass representing the schema for the discriminating variable used in the template fit.

    The discriminating variable is used to bin the input histograms in the template fit.
    It is expected to be a continuous variable with a lower and upper edge.

    Attributes
    ----------
    name: str
        The name of the discriminating variable in the input NTuples.
    label: str
        The label to be used for the discriminating variable in the plots.
    low_edge: float
        The lower edge of the discriminating variable.
    high_edge: float
        The upper edge of the discriminating variable.
    nbins_original: int
        The number of bins of the discriminating variable in the original histograms.
    """

    name     : str   = field(default = "tau_seed_qg_score")
    label    : str   = field(default = "q/g tagger score")
    low_edge : float = field(default = 0.0)
    high_edge: float = field(default = 1.0)
    nbins    : int   = field(default = 100)



@dataclass
class Config:
    """
    A dataclass representing the expected configuration schema.
    """

    test_file_name         : Optional[str] = field(default = "xTauFW_ssmutau_mc.root")
    disc_var               : DiscVarConfig = field(default_factory = DiscVarConfig)
    selection_function     : Optional[str] = field(default = "")
    weight_function        : Optional[str] = field(default = "")
    xs_weight_function     : Optional[str] = field(default = "")
    lumi                   : float         = field(default = 1.)

    
