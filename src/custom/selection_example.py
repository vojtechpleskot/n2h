import awkward as ak
from n2huff.utils import read_vector, read, data_periods

def basic_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                    n_e = None, n_mu = None, n_ph = None, n_tau = None, n_b = None,
                    eveto = None, jvt = None, truth_match = None):
    """A basic selection function, implementing common selections used in multiple regions.
    
    Parameters
    ----------
    n_x : int, optional
        Require exactly n_x objects of type x (e, mu, ph, tau, b).
        If None, no requirement on n_x is applied.
    eveto : str, optional
        Apply the tau electron RNN-based veto. Options are:
            - 't' : tight  eveto
            - 'm' : medium eveto
            - 'l' : loose  eveto
            - None : no electron veto is applied.
    jvt : str, optional
        Apply a JVT selection on jets. Options are:
            - 'h' : JVT > 0.8
            - 'l' : JVT < 0.8
            - None : no JVT cut is applied.
    truth_match : int, optional
        Apply truth matching for MC. Possible values are:
            - +1 : apply truth matching
            - -1 : invert truth matching (i.e., select fakes)
            - None : no truth matching is applied.
    Returns
    -------
    mask : ak.Array
        A boolean mask indicating which events pass the basic selection.    
    """

    logger.info("In the basic_selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Number of electrons cut.
    if n_e is not None:
        logger.info(f"Reading number of electrons and applying n_e = {n_e} selection")
        read(ttree, akarr, "n_electrons", entry_start, entry_stop)
        mask = mask & (akarr["n_electrons"] == n_e)

    # Number of muons cut.
    if n_mu is not None:
        logger.info(f"Reading number of muons and applying n_mu = {n_mu} selection")
        read(ttree, akarr, "n_muons", entry_start, entry_stop)
        mask = mask & (akarr["n_muons"] == n_mu)

    # Number of photons cut.
    if n_ph is not None:
        logger.info(f"Reading number of photons and applying n_ph = {n_ph} selection")
        read(ttree, akarr, "n_photons", entry_start, entry_stop)
        mask = mask & (akarr["n_photons"] == n_ph)

    # Number of taus cut.
    if n_tau is not None:
        logger.info(f"Reading number of taus and applying n_tau = {n_tau} selection")
        read(ttree, akarr, "n_taus", entry_start, entry_stop)
        mask = mask & (akarr["n_taus"] == n_tau)

    # Number of b-jets cut.
    if n_b is not None:
        logger.info(f"Reading number of b-jets and applying n_b = {n_b} selection")
        read(ttree, akarr, "n_bjets_GN2v01_FixedCutBEff_85", entry_start, entry_stop)
        mask = mask & (akarr["n_bjets_GN2v01_FixedCutBEff_85"] == n_b)

    # Tau electron veto cut.
    if eveto is not None:
        logger.info("Reading tau_electron_veto and applying selection")
        if eveto == 't':
            var_name = "tau_ele_rnn_tight"
        elif eveto == 'm':
            var_name = "tau_ele_rnn_medium"
        elif eveto == 'l':
            var_name = "tau_ele_rnn_loose"
        else:
            logger.warning(f"Invalid eveto value: {eveto}. No electron veto applied.")
            var_name = None
        if var_name is not None:
            read(ttree, akarr, var_name, entry_start, entry_stop)
            mask = mask & (akarr[var_name] == 1)

    # Tau seed JVT cut.
    if jvt is not None:
        logger.info("Reading tau_seed_jvt and applying selection")
        read(ttree, akarr, "tau_seed_jvt", entry_start, entry_stop)
        if jvt == 'h':
            mask = mask & (akarr["tau_seed_jvt"] > 0.8)
        elif jvt == 'l':
            mask = mask & (akarr["tau_seed_jvt"] < 0.8)
        else:
            logger.warning(f"Invalid jvt value: {jvt}. No JVT cut applied.")

    # Apply tau truth matching for MC.
    if truth_match is not None and sample != 'Data':
        m_tm = truth_matching(ttree, akarr, entry_start, entry_stop, sample, logger)
        if truth_match == 1:
            logger.info("Applying tau truth matching for MC")
            mask = mask & m_tm
        elif truth_match == -1:
            logger.info("Applying inverted tau truth matching for MC")
            mask = mask & (~m_tm)
        else:
            logger.warning(f"Invalid truth_match value: {truth_match}. No truth matching applied.")

    logger.info("Finished basic_selection selection function")
    return mask

def muon_trigger(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the muon_trigger selection function")
    mask = ak.Array([False] * len(akarr))

    # Single muon trigger specifications for each data period.
    GeV = 1.
    pt_min = { 
        15:      21.0 * GeV, 
        16:      27.3 * GeV,
        17:      27.3 * GeV,
        18:      27.3 * GeV,
        22:      25.2 * GeV,
        23:      25.2 * GeV,
        24:      25.2 * GeV,
    }

    triggers = {
        15:     ['muon_0_muon_trigmatch_HLT_mu20_iloose_L1MU15', 'muon_0_muon_trigmatch_HLT_mu40'],
        16:     ['muon_0_muon_trigmatch_HLT_mu26_ivarmedium', 'muon_0_muon_trigmatch_HLT_mu50'],
        17:     ['muon_0_muon_trigmatch_HLT_mu26_ivarmedium', 'muon_0_muon_trigmatch_HLT_mu50'],
        18:     ['muon_0_muon_trigmatch_HLT_mu26_ivarmedium', 'muon_0_muon_trigmatch_HLT_mu50'],
        22:     ['muon_0_muon_trigmatch_HLT_mu24_ivarmedium_L1MU14FCH', 'muon_0_muon_trigmatch_HLT_mu50_L1MU14FCH'],
        23:     ['muon_0_muon_trigmatch_HLT_mu24_ivarmedium_L1MU14FCH', 'muon_0_muon_trigmatch_HLT_mu50_L1MU14FCH'],
        24:     ['muon_0_muon_trigmatch_HLT_mu24_ivarmedium_L1MU14FCH', 'muon_0_muon_trigmatch_HLT_mu50_L1MU14FCH'],
    }

    # Read the muon 4-vector and convert it to a vector object
    logger.info("Reading muon 4-vector")
    read_vector(ttree, akarr, "muon_0_p4", entry_start, entry_stop)

    # Read run number
    logger.info("Reading run number")
    read(ttree, akarr, "run_number", entry_start, entry_stop)

    # Apply the period-dependent trigger selections
    for per in data_periods:
        m_pt   = akarr["muon_0_p4"].pt > pt_min[per]
        m_run  = (akarr["run_number"] >= data_periods[per][0]) & (akarr["run_number"] <= data_periods[per][1])
        m_trig = ak.Array([False] * len(akarr))
        for trig in triggers[per]:
            if trig in ttree.keys():
                logger.info(f"Reading trigger matching information: {trig}")
                read(ttree, akarr, trig, entry_start, entry_stop)
                m_trig = m_trig | (akarr[trig] == 1)
        # Combine the masks
        m_period = m_pt & m_run & m_trig
        # The final mask is the OR of all periods
        mask = mask | m_period

    logger.info("Finished muon_trigger selection function")
    return mask

def muon_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                   muons = [0]):
    """
    Muon ID and isolation selection function.
    
    Parameters
    ----------
    muons : List[int]
        List of muon indices to apply the selection to.
    """

    logger.info("In the muon_selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Apply muon ID and isolation selections
    logger.info("Reading muon ID and isolation and applying selections")
    for imu in muons:
        read(ttree, akarr, f"muon_{imu}_id_medium", entry_start, entry_stop)
        mask = mask & (akarr[f"muon_{imu}_id_medium"] == 1)
        read(ttree, akarr, f"muon_{imu}_iso_Tight_VarRad", entry_start, entry_stop)
        mask = mask & (akarr[f"muon_{imu}_iso_Tight_VarRad"] == 1)

    logger.info("Finished muon_selection selection function")
    return mask


def wmunu(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the wmunu selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Read the tau 4-vector and convert it to a vector object
    logger.info("Reading tau 4-vector")
    read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)

    # Require exactly one muon in the event.
    logger.info("Reading number of muons and applying selection")
    read(ttree, akarr, "n_muons", entry_start, entry_stop)
    mask = mask & (akarr["n_muons"] == 1)

    # Require opposite sign between tau and muon.
    logger.info("Reading muon and tau charges and applying selection")
    read(ttree, akarr, "muon_0_q", entry_start, entry_stop)
    read(ttree, akarr, "tau_q", entry_start, entry_stop)
    mask = mask & (akarr["muon_0_q"] * akarr["tau_q"] > 0)

    # Require tau pT > 20 GeV.
    logger.info("Applying tau pT > 20 GeV selection")
    mask = mask & (akarr["tau_p4"].pt > 20.0)

    # Apply tau truth matching for MC.
    if sample != 'Data':
        mask = mask & truth_matching(ttree, akarr, entry_start, entry_stop, sample, logger)

    logger.info("Finished wmunu selection function")
    return mask

def zmm(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the zmm selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    mask = mask & basic_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                  n_e = 0, n_mu = 2, n_ph = 0, n_tau = 1, n_b = 0,
                                  eveto = 't', jvt = 'h', truth_match = 1)

    # Apply muon trigger selection
    mask = mask & muon_trigger(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Apply muon ID and isolation selections
    mask = mask & muon_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                 muons = [0, 1])
    
    # Subleading muon pT > 15 GeV
    logger.info("Reading muon 4-vector")
    read_vector(ttree, akarr, "muon_1_p4", entry_start, entry_stop)
    mask = mask & (akarr["muon_1_p4"].pt > 15.0)

    # Opposite sign between the two muons
    logger.info("Reading muon charges and applying opposite sign selection")
    read(ttree, akarr, "muon_0_q", entry_start, entry_stop)
    read(ttree, akarr, "muon_1_q", entry_start, entry_stop)
    mask = mask & (akarr["muon_0_q"] * akarr["muon_1_q"] < 0)

    # Dimuon mass between 76 and 106 GeV
    logger.info("Calculating dimuon mass and applying mass window selection")
    read_vector(ttree, akarr, "muon_0_p4", entry_start, entry_stop)
    read_vector(ttree, akarr, "muon_1_p4", entry_start, entry_stop)
    dimuon_mass = (akarr["muon_0_p4"] + akarr["muon_1_p4"]).mass
    mask = mask & (dimuon_mass > 76.0) & (dimuon_mass < 106.0)

    logger.info("Finished zmm selection function")
    return mask

def ttbar(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the ttbar selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Require tau seed JVT > 0.8.
    logger.info("Reading tau_seed_jvt and applying selection")
    read(ttree, akarr, "tau_seed_jvt", entry_start, entry_stop)
    mask = mask & (akarr["tau_seed_jvt"] > 0.8)

    # Apply tau truth matching for MC.
    if sample != 'Data':
        mask = mask & truth_matching(ttree, akarr, entry_start, entry_stop, sample, logger)

    logger.info("Finished ttbar selection function")
    return mask

def mjh(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the mjh selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Require tau seed JVT > 0.8.
    logger.info("Reading tau_seed_jvt and applying selection")
    read(ttree, akarr, "tau_seed_jvt", entry_start, entry_stop)
    mask = mask & (akarr["tau_seed_jvt"] > 0.8)

    # Apply tau truth matching for MC.
    if sample != 'Data':
        mask = mask & truth_matching(ttree, akarr, entry_start, entry_stop, sample, logger)

    # # Read the tau + jet T&P trigger matching information
    # if sample == 'Data':
    #     trig = "HLT_tau25_medium1_tracktwoEF_resurrected"
    # else:
    #     trig = "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected"
    # logger.info("Reading tau + jet T&P trigger matching information")
    # read(ttree, akarr, trig, entry_start, entry_stop)
    # logger.info(f"tau_trigmatch: {akarr[trig]}")

    logger.info("Finished mjh selection function")
    return mask

def mjl(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the mjl selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Require tau seed JVT > 0.8.
    logger.info("Reading tau_seed_jvt and applying selection")
    read(ttree, akarr, "tau_seed_jvt", entry_start, entry_stop)
    mask = mask & (akarr["tau_seed_jvt"] < 0.8)

    # Apply tau truth matching for MC.
    if sample != 'Data':
        mask = mask & truth_matching(ttree, akarr, entry_start, entry_stop, sample, logger)

    logger.info("Finished mjl selection function")
    return mask

def truth_matching(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the truth_matching selection function")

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

    logger.info("Finished truth_matching selection function")
    return mask
