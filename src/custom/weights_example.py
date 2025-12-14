import awkward as ak
from n2huff.utils import read_vector, read

def wmunu(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the wmunu weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if sample == 'Data':
        logger.info("Data detected, returning weight of 1.0")
        return weight
    
    # Apply the MC event weight
    logger.info("Reading and applying MC event weight")
    read(ttree, akarr, "weight_mc", entry_start, entry_stop)
    weight = weight * akarr["weight_mc"]

    # Apply pileup weight if available
    logger.info("Reading and applying pileup weight")
    read(ttree, akarr, "NOMINAL_pileup_combined_weight", entry_start, entry_stop)
    weight = weight * akarr["NOMINAL_pileup_combined_weight"]

    # Apply muon trigger scale factor.
    logger.info("Reading and applying muon trigger scale factor")
    read(ttree, akarr, "muon_0_NOMINAL_MuEffSF_HLT_mu26_ivarmedium_OR_HLT_mu50_QualMedium", entry_start, entry_stop)
    weight = weight * akarr["muon_0_NOMINAL_MuEffSF_HLT_mu26_ivarmedium_OR_HLT_mu50_QualMedium"]

    # Apply muon0 isolation scale factor.
    logger.info("Reading and applying muon0 isolation scale factor")
    read(ttree, akarr, "muon_0_NOMINAL_MuEffSF_IsoTight_VarRad", entry_start, entry_stop)
    weight = weight * akarr["muon_0_NOMINAL_MuEffSF_IsoTight_VarRad"]

    # Apply muon0 reco scale factor.
    logger.info("Reading and applying muon0 reco scale factor")
    read(ttree, akarr, "muon_0_NOMINAL_MuEffSF_TTVA", entry_start, entry_stop)
    weight = weight * akarr["muon_0_NOMINAL_MuEffSF_TTVA"]

    # Apply muon0 TTVA scale factor.
    logger.info("Reading and applying muon0 TTVA scale factor")
    read(ttree, akarr, "muon_0_NOMINAL_MuEffSF_TTVA", entry_start, entry_stop)
    weight = weight * akarr["muon_0_NOMINAL_MuEffSF_TTVA"]

    logger.info("Finished wmunu weight function")
    return weight

def zmm(ttree, akarr, entry_start, entry_stop, sample, logger):

    logger.info("In the zmm weight function")

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if sample == 'Data':
        logger.info("Data detected, returning weight of 1.0")
        return weight
    
    # Apply the MC event weight
    logger.info("Reading and applying MC event weight")
    read(ttree, akarr, "weight_mc", entry_start, entry_stop)
    weight = weight * akarr["weight_mc"]

    # Apply pileup weight if available
    logger.info("Reading and applying pileup weight")
    read(ttree, akarr, "NOMINAL_pileup_combined_weight", entry_start, entry_stop)
    weight = weight * akarr["NOMINAL_pileup_combined_weight"]

    # Apply muon trigger scale factor.
    logger.info("Reading and applying muon trigger scale factor")
    read(ttree, akarr, "muon_0_NOMINAL_MuEffSF_HLT_mu26_ivarmedium_OR_HLT_mu50_QualMedium", entry_start, entry_stop)
    weight = weight * akarr["muon_0_NOMINAL_MuEffSF_HLT_mu26_ivarmedium_OR_HLT_mu50_QualMedium"]

    # Apply muon0 isolation scale factor.
    logger.info("Reading and applying muon0 isolation scale factor")
    read(ttree, akarr, "muon_0_iso_PflowTight_VarRad", entry_start, entry_stop)
    weight = weight * akarr["muon_0_iso_PflowTight_VarRad"]

    # Apply muon1 isolation scale factor.
    logger.info("Reading and applying muon1 isolation scale factor")
    read(ttree, akarr, "muon_1_iso_PflowTight_VarRad", entry_start, entry_stop)
    weight = weight * akarr["muon_1_iso_PflowTight_VarRad"]

    # Apply muon0 ID scale factor.
    logger.info("Reading and applying muon0 ID scale factor")
    read(ttree, akarr, "muon_0_id_tight", entry_start, entry_stop)
    weight = weight * akarr["muon_0_id_tight"]

    # Apply muon1 ID scale factor.
    logger.info("Reading and applying muon1 ID scale factor")
    read(ttree, akarr, "muon_1_id_tight", entry_start, entry_stop)
    weight = weight * akarr["muon_1_id_tight"]

    # Apply muon0 reco scale factor.
    logger.info("Reading and applying muon0 reco scale factor")
    read(ttree, akarr, "muon_0_NOMINAL_MuEffSF_Reco_QualMedium", entry_start, entry_stop)
    weight = weight * akarr["muon_0_NOMINAL_MuEffSF_Reco_QualMedium"]

    # Apply muon1 reco scale factor.
    logger.info("Reading and applying muon1 reco scale factor")
    read(ttree, akarr, "muon_1_NOMINAL_MuEffSF_Reco_QualMedium", entry_start, entry_stop)
    weight = weight * akarr["muon_1_NOMINAL_MuEffSF_Reco_QualMedium"]

    # Apply muon0 TTVA scale factor.
    logger.info("Reading and applying muon0 TTVA scale factor")
    read(ttree, akarr, "muon_0_NOMINAL_MuEffSF_TTVA", entry_start, entry_stop)
    weight = weight * akarr["muon_0_NOMINAL_MuEffSF_TTVA"]

    # Apply muon1 TTVA scale factor.
    logger.info("Reading and applying muon1 TTVA scale factor")
    read(ttree, akarr, "muon_1_NOMINAL_MuEffSF_TTVA", entry_start, entry_stop)
    weight = weight * akarr["muon_1_NOMINAL_MuEffSF_TTVA"]

    logger.info("Finished zmm weight function")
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