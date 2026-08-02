import os
import hist
import n2huff.utils
import awkward as ak

def fill_histograms(ttree, akarr, mask, weight, entry_start, entry_stop, sample, logger, histo_cfg, disc_var_cfg):
    """
    Parameters
    ----------
    histo_cfg: n2huff.configuration.HistoConfig
        Configuration object containing histogramming settings.
    disc_var_cfg: n2huff.configuration.DiscVarConfig
        Configuration object containing discriminating variable settings.
    all others: like in selection_example.py and weights_example.py
    """

    logger.info("Starting the fill_histograms function")
    
    # Read the tau 4-vector and convert it to a vector object
    logger.info("Reading necessary variables")
    n2huff.utils.read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)
    # Read the necessary variables
    n2huff.utils.read(ttree, akarr, "tau_jet_GNTauL_v0prune", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_jet_GNTauM_v0prune", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_jet_GNTauT_v0prune", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_n_charged_tracks", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_nn_decay_mode", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_seed_flavorlabel_part", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, disc_var_cfg.name, entry_start, entry_stop)

    # The commented dictionaries below are for reference.
    # However, the trigger name is specified in the command line, setting the option histo_cfg.trigger,
    # so these dictionaries are not used in the code.

    # run2_triggers = {
    #     # 2015 : "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected",
    #     2015 : "HLT_tau25_medium1_tracktwo_resurrected",
    #     # 2016 : "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected",
    #     2016 : "HLT_tau25_medium1_tracktwo_resurrected",
    #     # 2017 : "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected",
    #     2017 : "HLT_tau25_medium1_tracktwo_resurrected",
    #     2018 : "HLT_tau25_medium1_tracktwoEF_resurrected",
    # }

    # muon_triggers = {
    #     2022 : "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH",
    #     2023 : "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH",
    #     2024 : "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH",
    # }

    # electron_triggers = {
    #     2022 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
    #     2023 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1TAU12IM_03dRAB_L1eEM26M",
    #     2024 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1eEM26M",
    # }

    # gamma_triggers = {
    #     2022 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
    #     2023 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M",
    #     2024 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M",
    # }

    # jet_triggers = {
    #     2022 : "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100",
    #     2023 : "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100",
    #     2024 : "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1jJ160",
    # }

    logger.info("Preparing masks for histogram categories")

    # Prepare masks for abseta bins
    eta_masks = {
        'eta0-1.37'   : (abs(akarr["tau_p4"].eta) < 1.37),
        'eta1.52-2.5' : (abs(akarr["tau_p4"].eta) >= 1.52) & (abs(akarr["tau_p4"].eta) < 2.5),
    }
    
    # Prepare masks for decay modes
    dm_bins = [[0, 2], [3, 4]]
    dm_masks = {}
    for b in dm_bins:
        dm_masks[f'dm{b[0]}-{b[1]}'] = (akarr["tau_nn_decay_mode"] >= b[0]) & (akarr["tau_nn_decay_mode"] <= b[1])

    # Prepare masks for ID levels
    id_masks = {
        'antiLoose'  : akarr["tau_jet_GNTauL_v0prune"] == 0,
        'Loose'      : akarr["tau_jet_GNTauL_v0prune"] == 1,
        'antiMedium' : akarr["tau_jet_GNTauM_v0prune"] == 0,
        'Medium'     : akarr["tau_jet_GNTauM_v0prune"] == 1,
        'antiTight'  : akarr["tau_jet_GNTauT_v0prune"] == 0,
        'Tight'      : akarr["tau_jet_GNTauT_v0prune"] == 1,
    }

    # Filter out the ID levels that are not specified in histo_cfg.id_working_points.
    # The anti-ID levels are only kept if the corresponding ID level is specified in histo_cfg.id_working_points.
    id_masks = {k: v for k, v in id_masks.items() if (k in histo_cfg.id_working_points) or (k.startswith("anti") and k[4:] in histo_cfg.id_working_points)}

    # Prepare masks for pt bins
    pt_bins = []

    # Old pt binning; still used for the htt analysis
    if histo_cfg.binning_pt == "coarse":
        pt_bins = [[20, 25], [25, 30], [30, 35], [35, 40], [40, 45], [45, 50], [50, 60], [60, 70], [70, 90], [90, 150], [150, 300]] # 29.4.2026
        if sample == "FakeTau":
            pt_bins = [[20, 35], [35, 50], [50, 90], [90, 150], [150, 300]] # 29.4.2026

    # Main pt binning for ufftools
    elif histo_cfg.binning_pt == "fine":
        pt_bins = [[20, 25], [25, 30], [30, 35], [35, 40], [40, 45], [45, 50], [50, 55], [55, 60], [60, 65], [65, 70], [70, 75], [75, 80], [80, 85], [85, 90], [90, 95], [95, 100], [100, 110], [110, 120], [120, 130], [130, 140], [140, 150], [150, 160], [160, 170], [170, 180], [180, 190], [190, 200], [200, 250], [250, 300]]
        if sample == "FakeTau":
            pt_bins = [[20, 25], [25, 30], [30, 35], [35, 40], [40, 45], [45, 50], [50, 60], [60, 70], [70, 90], [90, 120], [120, 150], [150, 200], [200, 300]]

    # For testing purposes
    elif histo_cfg.binning_pt == "test":
        pt_bins = [[25, 35]]
        if sample == "FakeTau":
            pt_bins = [[20, 35]]

    pt_masks = {}
    for b in pt_bins:
        pt_masks[f'pt{b[0]}-{b[1]}'] = (akarr["tau_p4"].pt >= b[0]) & (akarr["tau_p4"].pt < b[1])

    # Prepare the trigger matching mask
    if histo_cfg.trigger == "":
        trig_masks = {"noTrig" : ak.Array([True] * len(akarr))}

    elif histo_cfg.trigger == "etau202223": # hack needed for the 2022+2023 samples combination

        mask = ak.Array([False] * len(akarr))

        triggers = {
            15 : "dummy_name", # not used, but needed to avoid a KeyError
            16 : "dummy_name", # not used, but needed to avoid a KeyError
            17 : "dummy_name", # not used, but needed to avoid a KeyError
            18 : "dummy_name", # not used, but needed to avoid a KeyError
            22 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
            23 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1TAU12IM_03dRAB_L1eEM26M",
            24 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1eEM26M",
        }

        # Read run number
        rn_name = n2huff.utils.read_run_number(ttree, akarr, entry_start, entry_stop, sample, logger)

        # Apply the period-dependent trigger selections
        for per in n2huff.utils.data_periods:
            m_run  = (akarr[rn_name] >= n2huff.utils.data_periods[per][0]) & (akarr[rn_name] <= n2huff.utils.data_periods[per][1])
            m_trig = ak.Array([False] * len(akarr))
            trig = triggers[per]
            if trig in ttree.keys():
                logger.debug(f"In fill_histograms(), reading trigger matching information: {trig}")
                n2huff.utils.read(ttree, akarr, trig, entry_start, entry_stop)
                m_trig = m_trig | (akarr[trig] == 1)
            # Combine the masks
            m_period = m_run & m_trig
            # The final mask is the OR of all periods
            mask = mask | m_period
        trig_masks = {"Trig" : mask}

    elif histo_cfg.trigger == "gammatau202223": # hack needed for the 2022+2023 samples combination

        mask = ak.Array([False] * len(akarr))

        triggers = {
            15 : "dummy_name", # not used, but needed to avoid a KeyError
            16 : "dummy_name", # not used, but needed to avoid a KeyError
            17 : "dummy_name", # not used, but needed to avoid a KeyError
            18 : "dummy_name", # not used, but needed to avoid a KeyError
            22 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
            23 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M",
            24 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M",
        }

        # Read run number
        rn_name = n2huff.utils.read_run_number(ttree, akarr, entry_start, entry_stop, sample, logger)

        # Apply the period-dependent trigger selections
        for per in n2huff.utils.data_periods:
            m_run  = (akarr[rn_name] >= n2huff.utils.data_periods[per][0]) & (akarr[rn_name] <= n2huff.utils.data_periods[per][1])
            m_trig = ak.Array([False] * len(akarr))
            trig = triggers[per]
            if trig in ttree.keys():
                logger.debug(f"In fill_histograms(), reading trigger matching information: {trig}")
                n2huff.utils.read(ttree, akarr, trig, entry_start, entry_stop)
                m_trig = m_trig | (akarr[trig] == 1)
            # Combine the masks
            m_period = m_run & m_trig
            # The final mask is the OR of all periods
            mask = mask | m_period
        trig_masks = {"Trig" : mask}

    else:
        n2huff.utils.read(ttree, akarr, histo_cfg.trigger, entry_start, entry_stop)
        trig_masks = {"Trig" : akarr[histo_cfg.trigger] == 1}

    # Prepare masks for parton flavours, if it is the 'FakeTau' sample
    if sample == "FakeTau":
        pf_masks = {
            'ffg' : akarr["tau_seed_flavorlabel_part"] == 21,
            'ffq' : (akarr["tau_seed_flavorlabel_part"] < 5) & (akarr["tau_seed_flavorlabel_part"] > 0),
            'ffb' : akarr["tau_seed_flavorlabel_part"] == 5,
        }


    # Dictionary to hold histograms
    histos = {}

    # Loop over all combinations and fill histograms
    logger.info("Filling histograms")
    for id_key, id_mask in id_masks.items():
        for trig_key, trig_mask in trig_masks.items():
            for dm_key, dm_mask in dm_masks.items():
                for pt_key, pt_mask in pt_masks.items():
                    for eta_key, eta_mask in eta_masks.items():
                        combined_mask = mask & id_mask & dm_mask & pt_mask & trig_mask & eta_mask
                        hist_name = f"{id_key}_{trig_key}_{sample}_{dm_key}_{eta_key}_{pt_key}"

                        # Fill the histograms.
                        if sample != "FakeTau":
                            h = hist.Hist(hist.axis.Regular(disc_var_cfg.nbins, disc_var_cfg.low_edge, disc_var_cfg.high_edge, label = disc_var_cfg.label), storage = hist.storage.Weight())
                            h.fill(akarr[disc_var_cfg.name][combined_mask], weight = weight[combined_mask])
                            h.view(flow = True)[1]  += h.view(flow = True)[0]
                            h.view(flow = True)[-2] += h.view(flow = True)[-1]
                            histos[hist_name] = h
                        else:
                            for pf_key, pf_mask in pf_masks.items():
                                combined_mask_pf = combined_mask & pf_mask
                                hist_name_pf = hist_name.replace(sample, pf_key)
                                h = hist.Hist(hist.axis.Regular(1, 0, 1, label = "syst"), storage = hist.storage.Weight())
                                h.fill(akarr[disc_var_cfg.name][combined_mask_pf], weight = weight[combined_mask_pf])
                                h.view(flow = True)[1]  += h.view(flow = True)[0]
                                h.view(flow = True)[-2] += h.view(flow = True)[-1]
                                histos[hist_name_pf] = h

    logger.info("Finished fill_histograms function")
    return histos