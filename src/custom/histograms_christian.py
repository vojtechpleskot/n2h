import os
import hist
import n2huff.utils
import awkward as ak

def fill_histograms(ttree, akarr, mask, weight, entry_start, entry_stop, data_type, logger):

    logger.info("Starting the fill_histograms function")
    
    # Read the tau 4-vector and convert it to a vector object
    logger.info("Reading necessary variables")
    n2huff.utils.read_vector(ttree, akarr, "met_p4", entry_start, entry_stop)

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
    dm_bins = [[1, 1], [2, 2]]
    dm_masks = {}
    for b in dm_bins:
        dm_masks[f'dm{b[0]}-{b[1]}'] = (akarr["n_muons_loose"] >= b[0]) & (akarr["n_muons_loose"] <= b[1])

    # Prepare masks for ID levels
    id_masks = {
        'antiLoose' : akarr["HLT_mu26_ivarmedium"] == 0,
        'Loose'     : akarr["HLT_mu26_ivarmedium"] == 1,
    }

    # Prepare masks for pt bins
    pt_bins = [[0, 0.5], [0.5, 1], [1, 1.5], [1.5, 2.0], [2.0, 2.5], [2.5, 3.0], [3.0, 3.5], [3.5, 4.0], [4.0, 4.5], [4.5, 5.0], [5.0, 5.5], [5.5, 6.0], [6.0, 6.5], [6.5, 7.0], [7.0, 7.5], [7.5, 8.0], [8.0, 8.5], [8.5, 9.0], [9.0, 9.5], [9.5, 10.0]]
    pt_masks = {}
    for b in pt_bins:
        pt_masks[f'pt{b[0]}-{b[1]}'] = (akarr["met_sig"] >= b[0]) & (akarr["met_sig"] < b[1])

    # Prepare masks for trigger matching
    trig_masks = {
        "Trig" : akarr["HLT_mu50"] == 1,
        "noTrig" : akarr["HLT_mu50"] == 0,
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
                    h = hist.Hist(hist.axis.Regular(100, 0, 1000, label="Sum ET"), storage = hist.storage.Weight()).fill(akarr["met_sumet"][combined_mask], weight = weight[combined_mask])
                    histos[hist_name] = h

    # # Fill a counter histogram
    # counter_name = "c"
    # if counter_name not in histos:
    #     histos[counter_name] = hist.Hist(hist.axis.Integer(0, 2, label="Event Count"), storage = hist.storage.Weight())
    # histos[counter_name].fill(ak.zeros_like(weight[mask]), weight = weight[mask])

    # Fill a pt distribution histogram
    pt_dist_name = "pt"
    if pt_dist_name not in histos:
        histos[pt_dist_name] = hist.Hist(hist.axis.Regular(2, 0, 300, label="Sum ET [GeV]"), storage = hist.storage.Weight())
    histos[pt_dist_name].fill(akarr["met_sumet"][mask], weight = weight[mask])

    logger.info("Finished fill_histograms function")
    return histos