import awkward as ak
from n2huff.utils import read, data_periods, read_run_number

def wmunu(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the wmunu weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if sample == 'Data':
        logger.info("Data detected, returning weight of 1.0")
        return weight
    
    # Apply the weights.
    weight = weight * basic_weight      (ttree, akarr, entry_start, entry_stop, sample, logger)
    weight = weight * muon_scale_factors(ttree, akarr, entry_start, entry_stop, sample, logger, muons = [0], trigger = True)

    logger.info("Finished wmunu weight function")
    return weight

def wmunu3j(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the wmunu3j weight function")

    # Start with the weight given by wmunu.
    weight = wmunu(ttree, akarr, entry_start, entry_stop, sample, logger)

    # Return weight of 1.0 for data
    if sample == 'Data':
        logger.info("Data detected, returning weight of 1.0")
        return weight
    
    # Apply the jet SFs.
    weight = weight * jet_scale_factors(ttree, akarr, entry_start, entry_stop, sample, logger, b_tagging = True)

    logger.info("Finished wmunu3j weight function")
    return weight

def zmm(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the zmm weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if sample == 'Data':
        logger.info("Data detected, returning weight of 1.0")
        return weight
    
    # Apply the weights.
    weight = weight * basic_weight      (ttree, akarr, entry_start, entry_stop, sample, logger)
    weight = weight * muon_scale_factors(ttree, akarr, entry_start, entry_stop, sample, logger, muons = [0, 1], trigger = True)

    logger.info("Finished zmm weight function")
    return weight

def ttbar(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the ttbar weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if sample == 'Data':
        logger.info("Data detected, returning weight of 1.0")
        return weight
    
    # Apply the weights.
    weight = weight * basic_weight          (ttree, akarr, entry_start, entry_stop, sample, logger)
    weight = weight * electron_scale_factors(ttree, akarr, entry_start, entry_stop, sample, logger, electrons = [0], trigger = True)
    weight = weight * muon_scale_factors    (ttree, akarr, entry_start, entry_stop, sample, logger, muons = [0])
    weight = weight * jet_scale_factors     (ttree, akarr, entry_start, entry_stop, sample, logger, b_tagging = True)

    logger.info("Finished ttbar weight function")
    return weight

def mj(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the mj weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if sample == 'Data':
        logger.info("Data detected, returning weight of 1.0")
        return weight
    
    # Apply the weights.
    weight = weight * basic_weight     (ttree, akarr, entry_start, entry_stop, sample, logger)
    weight = weight * jet_scale_factors(ttree, akarr, entry_start, entry_stop, sample, logger, b_tagging = False)

    logger.info("Finished mj weight function")
    return weight

def gamma(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the gamma weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if sample == 'Data':
        logger.info("Data detected, returning weight of 1.0")
        return weight
    
    # Apply the weights.
    weight = weight * basic_weight      (ttree, akarr, entry_start, entry_stop, sample, logger)

    logger.info("Finished gamma weight function")
    return weight

def xs_weight(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the xs_weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if sample == 'Data':
        logger.info("Data detected, returning weight of 1.0")
        return weight

    # Apply the cross-section weight
    logger.info("Reading and applying AMI cross-section")
    read(ttree, akarr, "AMI_cross_section", entry_start, entry_stop)
    weight = weight * akarr["AMI_cross_section"]

    # Apply the filter efficiency weight
    logger.info("Reading and applying filter efficiency")
    read(ttree, akarr, "filter_efficiency", entry_start, entry_stop)
    weight = weight * akarr["filter_efficiency"]

    # Apply the k-factor weight
    logger.info("Reading and applying k-factor")
    read(ttree, akarr, "kfactor", entry_start, entry_stop)
    weight = weight * akarr["kfactor"]

    # # The code below is commented out, as cross_section = AMI_cross_section * filter_efficiency * kfactor
    # # However, there is doubt about whether the kfactor is really included in the cross_section variable or not.
    # # Apply the cross_section weight
    # read(ttree, akarr, "cross_section", entry_start, entry_stop)
    # weight = weight * akarr["cross_section"]
    
    logger.info("Finished xs_weight function")
    return weight

def basic_weight(ttree, akarr, entry_start, entry_stop, sample, logger):
    """
    Apply the event weight and pileup weight.
    """

    logger.info("In the basic_weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))
    
    # Apply the MC event weight
    logger.info("Reading and applying MC event weight")
    read(ttree, akarr, "weight_mc", entry_start, entry_stop)
    weight = weight * akarr["weight_mc"]

    # Apply pileup weight if available
    logger.info("Reading and applying pileup weight")
    read(ttree, akarr, "NOMINAL_pileup_combined_weight", entry_start, entry_stop)
    weight = weight * akarr["NOMINAL_pileup_combined_weight"]

    logger.info("Finished basic_weight function")
    return weight

def muon_scale_factors(ttree, akarr, entry_start, entry_stop, sample, logger,
                       muons = [0], trigger = None):
    """
    Apply muon scale factors for the specified muons.

    Parameters
    ----------
    muons : List[int]
        List of muon indices to apply scale factors for.
        Set it to [0] to apply only for the leading muon,
        [1] for the subleading muon, or [0, 1] for both.
    trigger : Optional[bool]
        If True, apply trigger scale factor for the leading muon.
        Otherwise, do not apply any trigger scale factor.
    """

    logger.info("In the muon_scale_factors function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Apply the period-dependent trigger scale factors
    if trigger:

        logger.info("Applying period-dependent trigger scale factors")
        w_trig = ak.Array([1.0] * len(akarr))
        rn_name = read_run_number(ttree, akarr, entry_start, entry_stop, sample, logger)

        for per in data_periods:
            m_run = (akarr[rn_name] >= data_periods[per][0]) & (akarr[rn_name] <= data_periods[per][1])

            if per == 15:
                var_name = "muon_0_NOMINAL_MuEffSF_HLT_mu20_iloose_L1MU15_OR_HLT_mu40_QualMedium"
            elif per in [16, 17, 18]:
                var_name = "muon_0_NOMINAL_MuEffSF_HLT_mu26_ivarmedium_OR_HLT_mu50_QualMedium"
            elif per in [22, 23, 24]:
                var_name = "muon_0_NOMINAL_MuEffSF_HLT_mu24_ivarmedium_L1MU14FCH_OR_HLT_mu50_L1MU14FCH_QualMedium"
            else:
                var_name = None

            logger.info(f"Reading trigger scale factor for period {per}: {var_name}")
            try:
                read(ttree, akarr, var_name, entry_start, entry_stop)
                w_trig = w_trig * ak.where(m_run, akarr[var_name], 1.0)
            except:
                pass

        # Finally, apply the scale factor.
        weight = weight * w_trig
            
    # Apply muon isolation, reco, and TTVA scale factors.
    # Run 2 and 3 versions are the same for these.
    for imuon in muons:
        # Isolation.
        logger.info("Reading and applying muon isolation scale factors")
        read(ttree, akarr, f"muon_{imuon}_NOMINAL_MuEffSF_IsoTight_VarRad", entry_start, entry_stop)
        weight = weight * akarr[f"muon_{imuon}_NOMINAL_MuEffSF_IsoTight_VarRad"]
        # Reco.
        logger.info("Reading and applying muon reco scale factors")
        read(ttree, akarr, f"muon_{imuon}_NOMINAL_MuEffSF_Reco_QualMedium", entry_start, entry_stop)
        weight = weight * akarr[f"muon_{imuon}_NOMINAL_MuEffSF_Reco_QualMedium"]
        # TTVA.
        logger.info("Reading and applying muon TTVA scale factors")
        read(ttree, akarr, f"muon_{imuon}_NOMINAL_MuEffSF_TTVA", entry_start, entry_stop)
        weight = weight * akarr[f"muon_{imuon}_NOMINAL_MuEffSF_TTVA"]

    logger.info("Finished muon_scale_factors function")
    return weight

def electron_scale_factors(ttree, akarr, entry_start, entry_stop, sample, logger,
                           electrons = [0], trigger = None):
    """
    Apply electron scale factors for the specified electrons.

    Parameters
    ----------
    electrons : List[int]
        List of electron indices to apply scale factors for.
        Set it to [0] to apply only for the leading electron,
        [1] for the subleading electron, or [0, 1] for both.
    trigger : Optional[bool]
        If True, apply trigger scale factor for the leading electron.
        Otherwise, do not apply any trigger scale factor.
    """

    logger.info("In the electron_scale_factors function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Apply the period-dependent trigger scale factors
    if trigger:

        logger.info("Applying period-dependent trigger scale factors")
        w_trig = ak.Array([1.0] * len(akarr))
        rn_name = read_run_number(ttree, akarr, entry_start, entry_stop, sample, logger)

        for per in data_periods:
            m_run = (akarr[rn_name] >= data_periods[per][0]) & (akarr[rn_name] <= data_periods[per][1])

            if per in [15, 16, 17, 18]:
                var_name = "ele_0_NOMINAL_EleEffSF_SINGLE_E_2015_e24_lhmedium_L1EM20VH_OR_e60_lhmedium_OR_e120_lhloose_2016_2018_e26_lhtight_nod0_ivarloose_OR_e60_lhmedium_nod0_OR_e140_lhloose_nod0_TightLLH_d0z0_v13_isolTight"
            elif per == 22:
                var_name = "ele_0_NOMINAL_EleEffSF_e26_lhtight_ivarloose_L1EM22VHI_OR_e60_lhmedium_L1EM22VHI_OR_e140_lhloose_L1EM22VHI_TightLLH_isolTight_VarRad_2022"
            elif per == 23:
                var_name = "ele_0_NOMINAL_EleEffSF_e26_lhtight_ivarloose_L1eEM26M_OR_e60_lhmedium_L1eEM26M_OR_e140_lhloose_L1eEM26M_TightLLH_isolTight_VarRad_2023"
            elif per == 24:
                var_name = "ele_0_NOMINAL_EleEffSF_e26_lhtight_ivarloose_L1eEM26M_OR_e60_lhmedium_L1eEM26M_OR_e140_lhloose_L1eEM26M_TightLLH_isolTight_VarRad_2024"
            else:
                var_name = None

            logger.info(f"Reading trigger scale factor for period {per}: {var_name}")
            try:
                read(ttree, akarr, var_name, entry_start, entry_stop)
                w_trig = w_trig * ak.where(m_run, akarr[var_name], 1.0)
            except:
                pass
        # Finally, apply the scale factor.
        weight = weight * w_trig

    for iel in electrons:

        # Apply electron charge ID scale factor.
        logger.info("Reading and applying electron charge ID scale factor")
        read(ttree, akarr, f"ele_{iel}_NOMINAL_EleEffSF_ChargeID_MediumLLH_d0z0_v13_FCLoose", entry_start, entry_stop)
        weight = weight * akarr[f"ele_{iel}_NOMINAL_EleEffSF_ChargeID_MediumLLH_d0z0_v13_FCLoose"]

        # Apply electron isolation scale factor.
        logger.info("Reading and applying electron isolation scale factor")
        read(ttree, akarr, f"ele_{iel}_NOMINAL_EleEffSF_Isolation_tight_Tight_VarRad", entry_start, entry_stop)
        weight = weight * akarr[f"ele_{iel}_NOMINAL_EleEffSF_Isolation_tight_Tight_VarRad"]

        # Apply electron reco track scale factor.
        logger.info("Reading and applying electron reco track scale factor")
        read(ttree, akarr, f"ele_{iel}_NOMINAL_EleEffSF_offline_RecoTrk", entry_start, entry_stop)
        weight = weight * akarr[f"ele_{iel}_NOMINAL_EleEffSF_offline_RecoTrk"]

        # Apply electron id scale factor.
        logger.info("Reading and applying electron id scale factor")
        read(ttree, akarr, f"ele_{iel}_NOMINAL_EleEffSF_offline_TightLLH_d0z0_v18", entry_start, entry_stop)
        weight = weight * akarr[f"ele_{iel}_NOMINAL_EleEffSF_offline_TightLLH_d0z0_v18"]

    logger.info("Finished electron_scale_factors function")
    return weight

def jet_scale_factors(ttree, akarr, entry_start, entry_stop, sample, logger,
                      b_tagging = False):
    """
    Apply jet scale factors.

    Parameters
    ----------
    b_tagging : Optional[bool]
        If True, apply the b-tagging SF.
    """

    logger.info("In the jet_scale_factors function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Apply JVT scale factors for central jets.
    logger.info("Reading and applying JVT scale factors for central jets")
    read(ttree, akarr, "jet_NOMINAL_central_jets_global_effSF_JVT", entry_start, entry_stop)
    weight = weight * akarr["jet_NOMINAL_central_jets_global_effSF_JVT"]
    read(ttree, akarr, "jet_NOMINAL_central_jets_global_ineffSF_JVT", entry_start, entry_stop)
    weight = weight * akarr["jet_NOMINAL_central_jets_global_ineffSF_JVT"]
    
    # Apply JVT scale factors for forward jets.
    logger.info("Reading and applying JVT scale factors for forward jets")
    read(ttree, akarr, "jet_NOMINAL_forward_jets_global_effSF_JVT", entry_start, entry_stop)
    weight = weight * akarr["jet_NOMINAL_forward_jets_global_effSF_JVT"]
    read(ttree, akarr, "jet_NOMINAL_forward_jets_global_ineffSF_JVT", entry_start, entry_stop)
    weight = weight * akarr["jet_NOMINAL_forward_jets_global_ineffSF_JVT"]
    
    # Apply b-tagging scale factors if requested.
    if b_tagging:
        logger.info("Reading and applying b-tagging scale factors")
        read(ttree, akarr, "jet_NOMINAL_global_effSF_GN2v01_FixedCutBEff_70", entry_start, entry_stop)
        weight = weight * akarr["jet_NOMINAL_global_effSF_GN2v01_FixedCutBEff_70"]
    
    logger.info("Finished jet_scale_factors function")
    return weight