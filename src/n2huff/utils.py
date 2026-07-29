import vector
import awkward as ak
import logging
from typing import Optional
import pickle

# Define data periods by run number ranges.
data_periods = { 
    15 : [266904, 284484],
    16 : [297730, 311481],
    17 : [324320, 341649],
    18 : [341650, 427881],
    22 : [427882, 450359],
    23 : [450360, 456750],
    24 : [473235, 1000000000],
}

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

def read_run_number(ttree, akarr, entry_start, entry_stop, sample, logger):
    """
    Read the run number from the ttree and store it in the akarr dictionary.

    The name of the run number variable depends on whether the sample is "Data" or not,
    as we need to use the random run number in MC samples.

    Returns
    -------
    The name of the run number variable that was read.
    """
    logger.info("Reading run number")
    rn_name = "run_number" if sample == "Data" else "NOMINAL_pileup_random_run_number"
    read(ttree, akarr, rn_name, entry_start, entry_stop)
    return rn_name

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

def get_deepest_keys(data, current_depth=0, deepest_keys=None, max_depth=-1):
    """
    Recursively finds all keys at the deepest level of a nested dictionary.

    Parameters
    ----------
        data (dict):
            The dictionary to traverse.
        current_depth (int):
            The current depth of the recursion (starts at 0).
        deepest_keys (list):
            Stores the keys found at the maximum depth.
        max_depth (int):
            The maximum depth encountered so far.

    Returns
    -------
        list
            A list of all keys at the deepest level.
    """

    if deepest_keys is None:
        deepest_keys = []

    # 1. Update the deepest level tracking
    if current_depth > max_depth:
        max_depth = current_depth
        deepest_keys.clear() # Clear keys from previous (shallower) max_depth

    # 2. Traverse the dictionary items
    for key, value in data.items():
        # Check if the current key is at the current maximum depth
        if current_depth == max_depth:
            deepest_keys.append(key)

        # 3. Handle nested dictionaries (Recursion Step)
        if isinstance(value, dict):
            # Recurse and update max_depth with the result of the deeper call
            deepest_keys, max_depth = get_deepest_keys(
                value,
                current_depth + 1,
                deepest_keys,
                max_depth
            )

    return deepest_keys, max_depth

# We only need the keys list, so we'll wrap the function for clean output
def find_deepest_keys(data):
    """Wrapper function to return only the list of deepest keys."""
    keys_list, _ = get_deepest_keys(data)

    # Remove duplicates by converting to a set and back to a list.
    all_processes = list(set(keys_list))

    # There are duplicates if several processes have the same depth.
    # Remove all but one, and replace the process with a placeholder.

    # # Output names.
    # output_names = []
    # for name in all_processes:
    #     process = name.split('_')[2]  # e.g. Data
    #     output_names.append(name.replace(process, "{}"))
    # output_names = list(set(output_names))
    output_names = all_processes

    # Return.
    return output_names