import awkward as ak
from n2huff.utils import read_vector, read


def wmunu(ttree, akarr, entry_start, entry_stop, data_type, logger):

    logger.info("In the wmunu selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Read the tau 4-vector and convert it to a vector object
    logger.info("Reading tau 4-vector")
    read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)

    # Require exactly one tau in the event.
    logger.info("Reading number of taus and applying selection")
    read(ttree, akarr, "n_taus", entry_start, entry_stop)
    mask = mask & (akarr["n_taus"] == 1)

    # Require exactly one muon in the event.
    logger.info("Reading number of muons and applying selection")
    read(ttree, akarr, "n_muons", entry_start, entry_stop)
    mask = mask & (akarr["n_muons"] == 1)

    # Require opposite sign between tau and muon.
    logger.info("Reading lepton and tau charges and applying selection")
    read(ttree, akarr, "lep_0_q", entry_start, entry_stop)
    read(ttree, akarr, "tau_q", entry_start, entry_stop)
    mask = mask & (akarr["lep_0_q"] * akarr["tau_q"] > 0)

    # Require tau pT > 20 GeV.
    logger.info("Applying tau pT > 20 GeV selection")
    mask = mask & (akarr["tau_p4"].pt > 20.0)

    logger.info("Finished wmunu selection function")
    return mask