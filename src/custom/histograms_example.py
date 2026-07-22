import os
import hist
import n2huff.utils
import awkward as ak

def fill_histograms(ttree, akarr, mask, weight, entry_start, entry_stop, sample, logger):

    logger.info("Starting the fill_histograms function")
    
    # Read the tau 4-vector and convert it to a vector object
    logger.info("Reading necessary variables")
    n2huff.utils.read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)

    # Read the necessary variables
    n2huff.utils.read(ttree, akarr, "tau_jet_GNTauL_v0prune", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_jet_GNTauM_v0prune", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_jet_GNTauT_v0prune", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_n_charged_tracks", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_seed_qg_score", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_nn_decay_mode", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_seed_width", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_jet_width", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_seed_flavorlabel_part", entry_start, entry_stop)
    # n2huff.utils.read(ttree, akarr, "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH", entry_start, entry_stop)
    # logger.info(f"tau_nn_decay_mode: {akarr['tau_nn_decay_mode']}")
    # logger.info(f"tau_jet_GNTauL_v0prune: {akarr['tau_jet_GNTauL_v0prune']}")
    # logger.info(f"tau_n_charged_tracks: {akarr['tau_n_charged_tracks']}")
    # logger.info(f"tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH: {akarr['tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH']}")

    # # run 2 tau trig matching variables
    # HLT_tau25_medium1_tracktwo_L1TAU12_resurrected
    # HLT_tau25_medium1_tracktwo_resurrected
    # HLT_tau35_medium1_tracktwo_L1TAU20_resurrected
    # HLT_tau35_medium1_tracktwo_resurrected

    # muon_triggers = {
    #     2022 : "tau_trigmatch_HLT_mu24_ivarmedium_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH",
    #     2023 : "tau_trigmatch_HLT_mu24_ivarmedium_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH",
    #     2024 : "tau_trigmatch_HLT_mu24_ivarmedium_tau20_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH",
    # }

    # electron_triggers = {
    #     2022 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
    #     2023 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau20_mediumRNN_tracktwoMVA_probe_L1TAU12IM_03dRAB_L1eEM26M",
    #     2024 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau20_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1eEM26M",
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

    # Read trigger matching variables
    trig_vars = [
        "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau35_mediumRNN_tracktwoMVA_probe_L1TAU20IM_03dRAB_L1eEM26M",
        # "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
        # "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M",
        "tau_trigmatch_HLT_mu24_ivarmedium_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH",
        "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100",
    ]
    for var in trig_vars:
        if var in ttree:
            n2huff.utils.read(ttree, akarr, var, entry_start, entry_stop)

    # Prepare masks for abseta bins
    eta_masks = {
        'eta0-1.37'   : (abs(akarr["tau_p4"].eta) < 1.37),
        'eta1.52-2.5' : (abs(akarr["tau_p4"].eta) >= 1.52) & (abs(akarr["tau_p4"].eta) < 2.5),
    }
    
    # # Prepare masks for prongs
    # prong_masks = {
    #     1 : akarr["tau_n_charged_tracks"] == 1,
    #     3 : akarr["tau_n_charged_tracks"] == 3,
    # }

    logger.info("Preparing masks for histogram categories")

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

    # Prepare masks for pt bins
    pt_bins = [[20, 25], [25, 30], [30, 35], [35, 40], [40, 45], [45, 50], [50, 60], [60, 70], [70, 90], [90, 150], [150, 300]] # 29.4.2026
    if sample == "FakeTau":
        pt_bins = [[20, 35], [35, 50], [50, 90], [90, 150], [150, 300]] # 29.4.2026

    pt_bins = [[20, 25], [25, 30], [30, 35], [35, 40], [40, 45], [45, 50], [50, 55], [55, 60], [60, 65], [65, 70], [70, 75], [75, 80], [80, 85], [85, 90], [90, 95], [95, 100], [100, 110], [110, 120], [120, 130], [130, 140], [140, 150], [150, 160], [160, 170], [170, 180], [180, 190], [190, 200], [200, 250], [250, 300]]
    if sample == "FakeTau":
        pt_bins = [[20, 25], [25, 30], [30, 35], [35, 40], [40, 45], [45, 50], [50, 60], [60, 70], [70, 90], [90, 120], [120, 150], [150, 200], [200, 300]]

    # # For testing purposes
    # pt_bins = [[25, 35], [35, 50]]
    # if sample == "FakeTau":
    #     pt_bins = [[20, 35], [35, 50]]

    pt_masks = {}
    for b in pt_bins:
        pt_masks[f'pt{b[0]}-{b[1]}'] = (akarr["tau_p4"].pt >= b[0]) & (akarr["tau_p4"].pt < b[1])

    # Prepare masks for trigger matching
    # Create the trigger-matching mask as logical OR of all trigger matching variables
    trig_match_mask = ak.Array([False] * len(akarr))
    for var in trig_vars:
        if var in akarr.fields:
            trig_match_mask = trig_match_mask | (akarr[var] == 1)
    trig_masks = {
        "Trig" : trig_match_mask,
        "noTrig" : ak.Array([True] * len(akarr)),
    }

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
                    # combined_mask = mask & id_mask & dm_mask & pt_mask & trig_mask
                    # hist_name = f"{id_key}_{trig_key}_{sample}_{dm_key}_{pt_key}"
                    for eta_key, eta_mask in eta_masks.items():
                        combined_mask = mask & id_mask & dm_mask & pt_mask & trig_mask & eta_mask
                        hist_name = f"{id_key}_{trig_key}_{sample}_{dm_key}_{eta_key}_{pt_key}"

                        # Fill the histograms.
                        if sample != "FakeTau":
                            # h = hist.Hist(hist.axis.Regular(41, -0.01, 0.40, label = "width"), storage = hist.storage.Weight())
                            # h.fill(akarr["tau_jet_width"][combined_mask], weight = weight[combined_mask])
                            h = hist.Hist(hist.axis.Regular(100, 0, 1, label = "q/g score"), storage = hist.storage.Weight())
                            h.fill(akarr["tau_seed_qg_score"][combined_mask], weight = weight[combined_mask])
                            h.view(flow = True)[1]  += h.view(flow = True)[0]
                            h.view(flow = True)[-2] += h.view(flow = True)[-1]
                            histos[hist_name] = h
                        else:
                            for pf_key, pf_mask in pf_masks.items():
                                combined_mask_pf = combined_mask & pf_mask
                                hist_name_pf = hist_name.replace(sample, pf_key)
                                h = hist.Hist(hist.axis.Regular(1, 0, 1, label = "syst"), storage = hist.storage.Weight())
                                # h.fill(akarr["tau_jet_width"][combined_mask_pf], weight = weight[combined_mask_pf])
                                h.fill(akarr["tau_seed_qg_score"][combined_mask_pf], weight = weight[combined_mask_pf])
                                h.view(flow = True)[1]  += h.view(flow = True)[0]
                                h.view(flow = True)[-2] += h.view(flow = True)[-1]
                                histos[hist_name_pf] = h

    logger.info("Finished fill_histograms function")
    return histos