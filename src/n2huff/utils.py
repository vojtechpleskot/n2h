import vector
import awkward as ak
import logging
from typing import Optional
import pickle

def read_vector(ttree, akarr, var, entry_start, entry_stop):

    # Do nothing if the variable is already in the akarr dictionary.
    if var in akarr.fields:
        return
    
    # To ease conversion to vector objects
    vector.register_awkward()

    # Read the tau 4-vector from the ttree.
    p4 = ttree[var].array(library = "ak", entry_start = entry_start, entry_stop = entry_stop)

    # Read the tau 4-vector and convert it to a vector object
    v = ak.zip({
            'px' : p4['fP']['fX'],
            'py' : p4['fP']['fY'],
            'pz' : p4['fP']['fZ'],
            'E'  : p4['fE']},
            with_name = "Momentum4D")
    
    # Store the vector object in the akarr dictionary.
    akarr[var] = v

    return

def read(ttree, akarr, var, entry_start, entry_stop):

    if var not in akarr.fields:

        # Read the variable from the ttree.
        akarr[var] = ttree[var].array(library = "ak", entry_start = entry_start, entry_stop = entry_stop)

    return

def str2size(size_str: str):
    """Convert a size string with suffixes (e.g., '10MB', '5GB') to an integer number of bytes."""
    size_str = size_str.strip().upper()
    size_multipliers = {
        'B': 1,
        'KB': 1024,
        'MB': 1024**2,
        'GB': 1024**3,
        'TB': 1024**4,
        'K': 1024,
        'M': 1024**2,
        'G': 1024**3,
        'T': 1024**4,
    }

    for suffix, multiplier in size_multipliers.items():
        if size_str.endswith(suffix):
            number_part = size_str[:-len(suffix)].strip()
            return int(float(number_part) * multiplier)

    # If no suffix is found, assume it's in bytes
    return int(size_str)

def create_logger(name: str, level: str = "INFO", outdir: Optional[str] = None) -> logging.Logger:
    """
    Create a logger instance with a file handler that writes logs to a specified directory.

    Parameters
    ----------
    name : str
        The name of the logger.
    outdir : Optional[str]
        The output directory where the log file will be stored. If None, logs will not be written to a file.

    Returns
    -------
    logging.Logger
        The configured logger instance.
    """
    
    # Create a logger instance with the specified name.
    logger = logging.getLogger(name)

    # Convert the level to an integer.
    try:
        level_int = getattr(logging, level.upper())
    except:
        raise ValueError(f"Invalid logging level: {level}. Use one of the following strings: DEBUG, INFO, WARNING, ERROR, CRITICAL.")
    
    # Set the logging level.
    logger.setLevel(level_int)

    # Create a file handler if an output directory is specified.
    # If outdir is None, the logger will not write to a file.
    if outdir:
        file_handler = logging.FileHandler(f'{outdir}/{name}.log')
        file_handler.setLevel(level_int)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger