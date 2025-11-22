import awkward as ak
import n2huff.utils


def zll(ttree, akarr, entry_start, entry_stop, data_type, logger):

    logger.info("In the zll selection function")

    # Read the necessary variables
    n2huff.utils.read(ttree, akarr, "met_sig", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "n_muons", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "n_muons_loose", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "met_sumet", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "HLT_mu26_ivarmedium", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "HLT_mu50", entry_start, entry_stop)
    logger.info(f"met_sig: {akarr['met_sig']}")
    logger.info(f"met_sumet: {akarr['met_sumet']}")
    logger.info(f"HLT_mu26_ivarmedium: {akarr['HLT_mu26_ivarmedium']}")
    logger.info(f"HLT_mu50: {akarr['HLT_mu50']}")

    # Read the met 4-vector and convert it to a vector object
    n2huff.utils.read_vector(ttree, akarr, "met_p4", entry_start, entry_stop)

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Require exactly one tau in the event.
    logger.info("Reading number of muons and applying selection")
    n2huff.utils.read(ttree, akarr, "n_muons", entry_start, entry_stop)
    mask = mask & (akarr["n_muons"] == 2)

    # Require exactly one muon in the event.
    logger.info("Reading number of loose muons and applying selection")
    n2huff.utils.read(ttree, akarr, "n_muons_loose", entry_start, entry_stop)
    mask = mask & (akarr["n_muons_loose"] == 2)

    # Require met pT > 20 GeV.
    logger.info("Applying met pT > 20 GeV selection")
    mask = mask & (akarr["met_p4"].pt > 20.0)

    # Require met significance > 1.0
    logger.info("Applying met significance > 1.0 selection")
    n2huff.utils.read(ttree, akarr, "met_sig", entry_start, entry_stop)
    mask = mask & (akarr["met_sig"] > 1.0)

    logger.info("Finished zll selection function")
    return mask