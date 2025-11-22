import awkward as ak
import n2huff.utils

def zll(ttree, akarr, entry_start, entry_stop, data_type, logger):

    logger.info("In the wmunu weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if data_type == 'data':
        logger.info("Data detected, returning weight of 1.0")
        return weight
    
    # Apply the MC event weight
    logger.info("Reading and applying MC event weight")
    n2huff.utils.read(ttree, akarr, "weight_mc", entry_start, entry_stop)
    weight = weight * akarr["weight_mc"]

    # Apply pileup weight if available
    logger.info("Reading and applying pileup weight")
    n2huff.utils.read(ttree, akarr, "NOMINAL_pileup_combined_weight", entry_start, entry_stop)
    weight = weight * akarr["NOMINAL_pileup_combined_weight"]

    logger.info("Finished wmunu weight function")
    return weight

def xs_weight(ttree, akarr, entry_start, entry_stop, data_type, logger):

    logger.info("In the xs_weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if data_type == 'data':
        logger.info("Data detected, returning weight of 1.0")
        return weight

    # Apply the cross-section weight
    logger.info("Reading and applying AMI cross-section")
    n2huff.utils.read(ttree, akarr, "AMI_cross_section", entry_start, entry_stop)
    weight = weight * akarr["AMI_cross_section"]

    # Apply the filter efficiency weight
    logger.info("Reading and applying filter efficiency")
    n2huff.utils.read(ttree, akarr, "filter_efficiency", entry_start, entry_stop)
    weight = weight * akarr["filter_efficiency"]

    # Apply the k-factor weight
    logger.info("Reading and applying k-factor")
    n2huff.utils.read(ttree, akarr, "kfactor", entry_start, entry_stop)
    weight = weight * akarr["kfactor"]

    # # The code below is commented out, as cross_section = AMI_cross_section * filter_efficiency * kfactor
    # # However, there is doubt about whether the kfactor is really included in the cross_section variable or not.
    # # Apply the cross_section weight
    # read(ttree, akarr, "cross_section", entry_start, entry_stop)
    # weight = weight * akarr["cross_section"]
    
    logger.info("Finished xs_weight function")
    return weight