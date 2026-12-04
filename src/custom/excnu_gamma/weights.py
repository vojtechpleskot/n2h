import awkward as ak
from n2huff.utils import read, data_periods, read_run_number

def xs_weight(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the xs_weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    logger.info("Finished xs_weight function")
    return weight

def excnu_gamma(ttree, akarr, entry_start, entry_stop, sample, logger):
    """
    Apply the event weight and pileup weight.
    """

    logger.info("In the excnu_gamma function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Photon trigger weight
    logger.info("Applying photon trigger weight")
    weight = weight * 0.95

    # Photon isolation weight
    logger.info("Applying photon isolation weight")
    weight = weight * 0.80
    
    logger.info("Finished excnu_gamma function")
    return weight
