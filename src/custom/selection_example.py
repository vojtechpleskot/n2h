import awkward as ak
from n2huff.utils import read_vector, read


def wmunu(ttree, akarr, entry_start, entry_stop, sample, logger):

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

def zmm(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the zmm selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Tau truth matching for MC.
    if sample != 'Data':
        logger.info("Applying tau truth matching for MC")
        read(ttree, akarr, "tau_matched_isEle" , entry_start, entry_stop)
        read(ttree, akarr, "tau_matched_isMuon", entry_start, entry_stop)
        read(ttree, akarr, "tau_matched_isTau" , entry_start, entry_stop)
        m1 = (akarr["tau_matched_isEle" ] == 1)
        m2 = (akarr["tau_matched_isMuon"] == 1)
        m3 = (akarr["tau_matched_isTau" ] == 1)
        m = m1 | m2
        m = m | m3
        mask = mask & m

    # # Read the tau 4-vector and convert it to a vector object
    # logger.info("Reading tau 4-vector")
    # read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)

    # # Require exactly one tau in the event.
    # logger.info("Reading number of taus and applying selection")
    # read(ttree, akarr, "n_taus", entry_start, entry_stop)
    # mask = mask & (akarr["n_taus"] == 1)

    # # Require exactly one muon in the event.
    # logger.info("Reading number of muons and applying selection")
    # read(ttree, akarr, "n_muons", entry_start, entry_stop)
    # mask = mask & (akarr["n_muons"] == 2)

    # # Require opposite sign between the muons.
    # logger.info("Reading muon charges and applying selection")
    # read(ttree, akarr, "muon_0_q", entry_start, entry_stop)
    # read(ttree, akarr, "muon_1_q", entry_start, entry_stop)
    # mask = mask & (akarr["muon_0_q"] * akarr["muon_1_q"] > 0)

    # # Require tau pT > 20 GeV.
    # logger.info("Applying tau pT > 20 GeV selection")
    # mask = mask & (akarr["tau_p4"].pt > 20.0)

    logger.info("Finished zmm selection function")
    return mask

def mj(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the mj selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # # Read the tau 4-vector and convert it to a vector object
    # logger.info("Reading tau 4-vector")
    # read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)

    # # Require exactly one tau in the event.
    # logger.info("Reading number of taus and applying selection")
    # read(ttree, akarr, "n_taus", entry_start, entry_stop)
    # mask = mask & (akarr["n_taus"] == 1)

    # # Require tau pT > 20 GeV.
    # logger.info("Applying tau pT > 20 GeV selection")
    # mask = mask & (akarr["tau_p4"].pt > 20.0)

    # Read the tau + jet T&P trigger matching information
    if sample == 'Data':
        trig = "HLT_tau25_medium1_tracktwoEF_resurrected"
    else:
        trig = "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected"
    logger.info("Reading tau + jet T&P trigger matching information")
    read(ttree, akarr, trig, entry_start, entry_stop)
    logger.info(f"tau_trigmatch: {akarr[trig]}")

    logger.info("Finished mj selection function")
    return mask