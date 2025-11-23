import os
import hist
import n2huff.utils
import awkward as ak

def fill_histograms(ttree, akarr, mask, weight, entry_start, entry_stop, data_type, logger):

    logger.info("Starting the fill_histograms function")
    
    # Read the tau 4-vector and convert it to a vector object
    logger.info("Reading necessary variables")
    n2huff.utils.read_vector(ttree, akarr, "tau_p4", entry_start, entry_stop)

    # Read the necessary variables
    n2huff.utils.read(ttree, akarr, "tau_jet_GNTauL_v0prune", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_n_charged_tracks", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_seed_qg_score", entry_start, entry_stop)
    n2huff.utils.read(ttree, akarr, "tau_nn_decay_mode", entry_start, entry_stop)
    # n2huff.utils.read(ttree, akarr, "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH", entry_start, entry_stop)
    # logger.info(f"tau_nn_decay_mode: {akarr['tau_nn_decay_mode']}")
    # logger.info(f"tau_jet_GNTauL_v0prune: {akarr['tau_jet_GNTauL_v0prune']}")
    # logger.info(f"tau_n_charged_tracks: {akarr['tau_n_charged_tracks']}")
    # logger.info(f"tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH: {akarr['tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH']}")


    # # Prepare masks for abseta bins
    # eta_masks = [
    #     (abs(akarr["tau_p4"].eta) < 1.37),
    #     (abs(akarr["tau_p4"].eta) >= 1.52) & (abs(akarr["tau_p4"].eta) < 2.5),
    # ]
    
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
        'antiLoose' : akarr["tau_jet_GNTauL_v0prune"] == 0,
        'Loose'     : akarr["tau_jet_GNTauL_v0prune"] == 1,
    }

    # Prepare masks for pt bins
    pt_bins = [[20, 25], [25, 30], [30, 35], [35, 40], [40, 45], [45, 50], [50, 60], [60, 70], [70, 90], [90, 150], [150, 300]]
    pt_masks = {}
    for b in pt_bins:
        pt_masks[f'pt{b[0]}-{b[1]}'] = (akarr["tau_p4"].pt >= b[0]) & (akarr["tau_p4"].pt < b[1])

    # Prepare masks for trigger matching
    trig_masks = {
        # "Trig" : (akarr["tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH"] == 1),
        "Trig" : ak.Array([True] * len(akarr)), # before the trigger harmonization takes place
        "noTrig" : ak.Array([True] * len(akarr)),
    }

    # Dictionary to hold histograms
    histos = {}

    # Label Data or RealTau, required by ufftools
    label = "Data" if data_type == 'data' else "RealTau"

    # Loop over all combinations and fill histograms
    logger.info("Filling histograms")
    for id_key, id_mask in id_masks.items():
        for trig_key, trig_mask in trig_masks.items():
            for dm_key, dm_mask in dm_masks.items():
                for pt_key, pt_mask in pt_masks.items():
                    combined_mask = mask & id_mask & dm_mask & pt_mask & trig_mask
                    hist_name = f"{id_key}_{trig_key}_{label}_{dm_key}_{pt_key}"
                    h = hist.Hist(hist.axis.Regular(100, 0, 1, label="q/g score"), storage = hist.storage.Weight()).fill(akarr["tau_seed_qg_score"][combined_mask], weight = weight[combined_mask])
                    histos[hist_name] = h

    # # Fill a counter histogram
    # counter_name = "c"
    # if counter_name not in histos:
    #     histos[counter_name] = hist.Hist(hist.axis.Integer(0, 2, label="Event Count"), storage = hist.storage.Weight())
    # histos[counter_name].fill(ak.zeros_like(weight[mask]), weight = weight[mask])

    # Fill a pt distribution histogram
    pt_dist_name = "pt"
    if pt_dist_name not in histos:
        histos[pt_dist_name] = hist.Hist(hist.axis.Regular(2, 0, 300, label="Tau pT [GeV]"), storage = hist.storage.Weight())
    histos[pt_dist_name].fill(akarr["tau_p4"].pt[mask], weight = weight[mask])

    logger.info("Finished fill_histograms function")
    return histos