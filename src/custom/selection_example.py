import awkward as ak
from n2huff.utils import read_vector, read, data_periods, read_run_number

def basic_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                    n_e = None, n_mu = None, n_ph = None, n_tau = None, n_b = None,
                    eveto = None, jvt = None):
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
        read(ttree, akarr, "n_bjets_GN2v01_FixedCutBEff_70", entry_start, entry_stop)
        mask = mask & (akarr["n_bjets_GN2v01_FixedCutBEff_70"] == n_b)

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
    if sample != 'Data':
        logger.info("Applying tau truth matching for MC")
        mask = mask & truth_matching(ttree, akarr, entry_start, entry_stop, sample, logger)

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
    rn_name = read_run_number(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Apply the period-dependent trigger selections
    for per in data_periods:
        m_pt   = akarr["muon_0_p4"].pt > pt_min[per]
        m_run  = (akarr[rn_name] >= data_periods[per][0]) & (akarr[rn_name] <= data_periods[per][1])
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

    logger.info("Finished muon_selection function")
    return mask

def electron_trigger(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the electron_trigger selection function")
    mask = ak.Array([False] * len(akarr))

    # Single electron trigger specifications for each data period.
    GeV = 1.
    pt_min = { 
        15:      25*GeV,
        16:      27*GeV,
        17:      27*GeV,
        18:      27*GeV,
        22:      27*GeV,
        23:      27*GeV,
        24:      27*GeV,
    }
    
    triggers = {
        15:     ['ele_0_ele_trigmatch_HLT_e24_lhmedium_L1EM20VH', 'ele_0_ele_trigmatch_HLT_e60_lhmedium', 'ele_0_ele_trigmatch_HLT_e120_lhloose'],
        16:     ['ele_0_ele_trigmatch_HLT_e26_lhtight_nod0_ivarloose', 'ele_0_ele_trigmatch_HLT_e60_lhmedium_nod0', 'ele_0_ele_trigmatch_HLT_e140_lhloose_nod0'],
        17:     ['ele_0_ele_trigmatch_HLT_e26_lhtight_nod0_ivarloose', 'ele_0_ele_trigmatch_HLT_e60_lhmedium_nod0', 'ele_0_ele_trigmatch_HLT_e140_lhloose_nod0'],
        18:     ['ele_0_ele_trigmatch_HLT_e26_lhtight_nod0_ivarloose', 'ele_0_ele_trigmatch_HLT_e60_lhmedium_nod0', 'ele_0_ele_trigmatch_HLT_e140_lhloose_nod0'],
        22:     ['ele_0_ele_trigmatch_HLT_e26_lhtight_ivarloose_L1EM22VHI', 'ele_0_ele_trigmatch_HLT_e60_lhmedium_L1EM22VHI', 'ele_0_ele_trigmatch_HLT_e140_lhloose_L1EM22VHI'],
        23:     ['ele_0_ele_trigmatch_HLT_e26_lhtight_ivarloose_L1eEM26M', 'ele_0_ele_trigmatch_HLT_e60_lhmedium_L1eEM26M', 'ele_0_ele_trigmatch_HLT_e140_lhloose_L1eEM26M'],
        24:     ['ele_0_ele_trigmatch_HLT_e26_lhtight_ivarloose_L1eEM26M', 'ele_0_ele_trigmatch_HLT_e60_lhmedium_L1eEM26M', 'ele_0_ele_trigmatch_HLT_e140_lhloose_L1eEM26M'],
    }

    # Read the electron 4-vector and convert it to a vector object
    logger.info("Reading electron 4-vector")
    read_vector(ttree, akarr, "ele_0_p4", entry_start, entry_stop)

    # Read run number
    rn_name = read_run_number(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Apply the period-dependent trigger selections
    for per in data_periods:
        m_pt   = akarr["ele_0_p4"].pt > pt_min[per]
        m_run  = (akarr[rn_name] >= data_periods[per][0]) & (akarr[rn_name] <= data_periods[per][1])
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

    logger.info("Finished electron_trigger selection function")
    return mask

def electron_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                       electrons = [0]):
    """
    Electron ID and isolation selection function.
    
    Parameters
    ----------
    electrons : List[int]
        List of electron indices to apply the selection to.
    """

    logger.info("In the electron_selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Electron ID and isolation
    logger.info("Reading electron ID and isolation and applying selections")
    for iel in electrons:
        read(ttree, akarr, f"ele_{iel}_id_tight", entry_start, entry_stop)
        mask = mask & (akarr[f"ele_{iel}_id_tight"] == 1)
        read(ttree, akarr, f"ele_{iel}_iso_Tight_VarRad", entry_start, entry_stop)
        mask = mask & (akarr[f"ele_{iel}_iso_Tight_VarRad"] == 1)

    logger.info("Finished electron_selection function")
    return mask

def jet_trigger(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the jet_trigger selection function")
    mask = ak.Array([False] * len(akarr))

    # Single jet trigger specifications for each data period.
    GeV = 1.
    pt_min = { 
        15:      445. * GeV, 
        16:      445. * GeV,
        17:      470. * GeV,
        18:      470. * GeV,
        # 22:      525. * GeV,
        # 23:      525. * GeV,
        # 24:      525. * GeV,
        22:      470. * GeV,
        23:      470. * GeV,
        24:      470. * GeV,
    }

    triggers = {
        15:     ['HLT_j380'],
        16:     ['HLT_j380'],
        17:     ['HLT_j420'],
        18:     ['HLT_j420'],
        22:     ['HLT_j420_pf_ftf_preselj225_L1J100'],
        23:     ['HLT_j420_pf_ftf_preselj225_L1J100'],
        24:     ['HLT_j400_pf_ftf_preselj225_L1jJ160'],
    }

    # Read the jet 4-vector and convert it to a vector object
    logger.info("Reading jet 4-vectors")
    read_vector(ttree, akarr, "jets_p4", entry_start, entry_stop)
    # Get the leading jet
    j0 = ak.pad_none(akarr["jets_p4"], target = 1, axis = 1)[:,0]

    # Read run number
    rn_name = read_run_number(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Apply the period-dependent trigger selections
    for per in data_periods:
        m_pt   = ak.fill_none(j0.pt > pt_min[per], False)
        m_run  = (akarr[rn_name] >= data_periods[per][0]) & (akarr[rn_name] <= data_periods[per][1])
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

    logger.info("Finished jet_trigger selection function")
    return mask

def mj_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                 jvt = None):
    """
    mj selection criteria.
    """

    logger.info("In the mj_selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Basic selection
    mask = mask & basic_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                  n_e = 0, n_mu = 0, n_ph = 0, n_tau = 1, n_b = 0,
                                  eveto = 'l', jvt = jvt)
    
    # Jet trigger selection
    mask = mask & jet_trigger(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Get the 4-momenta of leading and subleading jets
    logger.info("Getting leading and subleading jet 4-vectors")
    read_vector(ttree, akarr, 'jets_p4', entry_start = 0, entry_stop = len(akarr))
    p4 = ak.pad_none(akarr["jets_p4"], target = 3, axis = 1) # Pad to ensure at least 3 jets
    j0 = p4[:,0]
    j1 = p4[:,1]
    j2 = p4[:,2]

    # At least two jets in the event
    logger.info("Applying n_jets >= 2 selection")
    mask = mask & (ak.count(p4, axis = 1) >= 2) # Unlike ak.num, this counts only non-None entries

    # Absolute eta of both jets < 3.0
    logger.info("Applying |eta| < 3.0 selection for leading and subleading jets")
    mask = mask & ak.fill_none(abs(j0.eta) < 3.0, False)
    mask = mask & ak.fill_none(abs(j1.eta) < 3.0, False)

    # Delta phi between the two jets > 2.7
    logger.info("Applying Delta phi > 2.7 selection between leading and subleading jets")
    mask = mask & ak.fill_none(j0.deltaphi(j1) > 2.7, False)

    # Relative tau pt cut
    logger.info("Reading tau 4-vector and applying the relative pt cut")
    read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)
    mask = mask & ak.fill_none(akarr["tau_p4"].pt < (j0.pt + j1.pt) / 8., False)

    # Two jets OR third jet pt < tau pt
    logger.info("Applying two jets OR third jet pt < tau pt selection")
    m_2j = ak.count(p4, axis = 1) == 2
    m_j3 = ak.fill_none(j2.pt < akarr["tau_p4"].pt, False)
    mask = mask & (m_2j | m_j3)

    logger.info("Finished mj_selection function")
    return mask

def gamma_trigger(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the gamma_trigger selection function")
    mask = ak.Array([False] * len(akarr))

    # Single gamma trigger specifications for each data period.
    GeV = 1.
    pt_min = { 
        15:      125.0 * GeV, 
        16:      145.0 * GeV,
        17:      145.0 * GeV,
        18:      145.0 * GeV,
        22:      145.0 * GeV,
        23:      145.0 * GeV,
        24:      145.0 * GeV,
    }

    triggers = {
        15 : ["HLT_g120_loose"],
        16 : ["HLT_g140_loose"],
        17 : ["HLT_g140_loose"],
        18 : ["HLT_g140_loose"],
        22 : ["HLT_g140_loose_L1EM22VHI"],
        23 : ["HLT_g140_loose_L1eEM26M"],
        24 : ["HLT_g140_loose_L1eEM26M"],
    }

    # Read the gamma 4-vector and convert it to a vector object
    logger.info("Reading gamma 4-vector")
    read_vector(ttree, akarr, "gamma_p4", entry_start, entry_stop)

    # Read run number
    rn_name = read_run_number(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Apply the period-dependent trigger selections
    for per in data_periods:
        m_pt   = akarr["gamma_p4"].pt > pt_min[per]
        m_run  = (akarr[rn_name] >= data_periods[per][0]) & (akarr[rn_name] <= data_periods[per][1])
        m_trig = ak.Array([False] * len(akarr))
        for trig in triggers[per]:
            if trig in ttree.keys():
                logger.info(f"Reading trigger information: {trig}")
                read(ttree, akarr, trig, entry_start, entry_stop)
                m_trig = m_trig | (akarr[trig] == 1)
        # Combine the masks
        m_period = m_pt & m_run & m_trig
        # The final mask is the OR of all periods
        mask = mask | m_period

    logger.info("Finished gamma_trigger selection function")
    return mask

def gamma_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
          jvt = None):

    logger.info("In the gamma_selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    mask = mask & basic_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                  n_e = 0, n_mu = 0, n_ph = 1, n_tau = 1,
                                  eveto = 'l', jvt = jvt)

    # Apply gamma trigger selection
    mask = mask & gamma_trigger(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Delta R(gamma, tau) > 0.2
    logger.info("Calculating Delta R between gamma and tau and applying selection")
    read_vector(ttree, akarr, "gamma_p4", entry_start, entry_stop)
    read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)
    mask = mask & (akarr["tau_p4"].deltaR(akarr["gamma_p4"]) > 0.2)

    logger.info("Finished the gamma_selection function")
    return mask

def wmunu_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
          jvt = None):

    logger.info("In the wmunu_selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    mask = mask & basic_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                  n_e = 0, n_mu = 1, n_ph = 0, n_tau = 1,
                                  eveto = 'l', jvt = jvt)

    # Apply muon trigger selection
    mask = mask & muon_trigger(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Apply muon ID and isolation selections
    mask = mask & muon_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                 muons = [0])

    # Same sign of the tau and the muon.
    logger.info("Reading muon and tau charges and applying selection")
    read(ttree, akarr, "muon_0_q", entry_start, entry_stop)
    read(ttree, akarr, "tau_q", entry_start, entry_stop)
    mask = mask & (akarr["muon_0_q"] * akarr["tau_q"] > 0)

    # Delta R(muon, tau) > 0.4
    logger.info("Calculating Delta R between muon and tau and applying selection")
    read_vector(ttree, akarr, "muon_0_p4", entry_start, entry_stop)
    read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)
    mask = mask & (akarr["tau_p4"].deltaR(akarr["muon_0_p4"]) > 0.4)

    logger.info("Finished the wmunu_selection function")
    return mask

def zmm_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                  jvt = None):

    logger.info("In the zmm_selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    mask = mask & basic_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                  n_e = 0, n_mu = 2, n_ph = 0, n_tau = 1, n_b = 0,
                                  eveto = 'l', jvt = jvt)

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

    logger.info("Finished the zmm_selection function")
    return mask

def ttbar_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                    jvt = None):

    logger.info("In the ttbar_selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    mask = mask & basic_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                  n_e = 1, n_mu = 1, n_ph = 0, n_tau = 1,
                                  eveto = 'l', jvt = jvt)

    # Electron trigger
    mask = mask & electron_trigger(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Electron ID and isolation
    mask = mask & electron_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                     electrons = [0])
    
    # Muon ID and isolation selections
    mask = mask & muon_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                                 muons = [0])
    
    # Muon pT > 10 GeV
    logger.info("Reading muon 0 4-vector")
    read_vector(ttree, akarr, "muon_0_p4", entry_start, entry_stop)
    mask = mask & (akarr["muon_0_p4"].pt > 10.0)

    # Opposite sign between the electron and muon
    logger.info("Reading muon and electron charges and applying opposite sign selection")
    read(ttree, akarr, "muon_0_q", entry_start, entry_stop)
    read(ttree, akarr, "ele_0_q", entry_start, entry_stop)
    mask = mask & (akarr["muon_0_q"] * akarr["ele_0_q"] < 0)

    # Number of b-jets >= 1
    logger.info("Reading number of b-jets and applying n_b >= 1 selection")
    read(ttree, akarr, "n_bjets_GN2v01_FixedCutBEff_85", entry_start, entry_stop)
    mask = mask & (akarr["n_bjets_GN2v01_FixedCutBEff_85"] >= 1)

    logger.info("Finished the ttbar_selection function")
    return mask

def zmm(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the zmm selection function")
    mask = zmm_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                         jvt = 'h')
    logger.info("Finished the zmm selection function")
    return mask

def zmml(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the zmml selection function")
    mask = zmm_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                         jvt = 'l')
    logger.info("Finished the zmml selection function")
    return mask

def zmmall(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the zmmall selection function")
    mask = zmm_selection(ttree, akarr, entry_start, entry_stop, sample, logger)
    logger.info("Finished the zmmall selection function")
    return mask

def ttbar(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the ttbar selection function")

    mask = ttbar_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                           jvt = 'h')

    logger.info("Finished the ttbar selection function")
    return mask

def ttbarl(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the ttbarl selection function")

    mask = ttbar_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                           jvt = 'l')

    logger.info("Finished the ttbarl selection function")
    return mask

def mjh(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the mjh selection function")
    mask = mj_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                        jvt = 'h')
    logger.info("Finished the mjh selection function")
    return mask

def mjl(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the mjl selection function")
    mask = mj_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                        jvt = 'l')
    logger.info("Finished the mjl selection function")
    return mask

def wmunu(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the wmunu selection function")
    mask = wmunu_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                           jvt = 'h')
    logger.info("Finished the wmunu selection function")
    return mask

def wmunul(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the wmunul selection function")
    mask = wmunu_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                           jvt = 'l')
    logger.info("Finished the wmunul selection function")
    return mask

def wmunuall(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the wmunuall selection function")
    mask = wmunu_selection(ttree, akarr, entry_start, entry_stop, sample, logger)
    logger.info("Finished the wmunuall selection function")
    return mask

def wmunu3j(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the wmunu3j selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    mask = mask & wmunu(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Number of b-jets cut.
    logger.info(f"Reading number of b-jets and applying n_b >= 1 selection")
    read(ttree, akarr, "n_bjets_GN2v01_FixedCutBEff_70", entry_start, entry_stop)
    mask = mask & (akarr["n_bjets_GN2v01_FixedCutBEff_70"] >= 1)

    # Number of jets cut.
    logger.info(f"Reading number of jets and applying n_jets >= 3 selection")
    read(ttree, akarr, "n_jets", entry_start, entry_stop)
    mask = mask & (akarr["n_jets"] >= 3)

    logger.info("Finished the wmunu3j selection function")
    return mask

def gammal(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the gammal selection function")
    mask = gamma_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                           jvt = 'l')
    logger.info("Finished the gammal selection function")
    return mask

def gammah(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the gammah selection function")
    mask = gamma_selection(ttree, akarr, entry_start, entry_stop, sample, logger,
                           jvt = 'h')
    logger.info("Finished the gammah selection function")
    return mask

def gammaall(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In the gammaall selection function")
    mask = gamma_selection(ttree, akarr, entry_start, entry_stop, sample, logger)
    logger.info("Finished the gammaall selection function")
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

        if sample == 'RealTau':
            logger.info("Applying RealTau sample specific truth matching")
        elif sample == 'FakeTau':
            logger.info("Applying FakeTau sample specific truth matching")
            mask = ~mask

    logger.info("Finished truth_matching selection function")
    return mask
