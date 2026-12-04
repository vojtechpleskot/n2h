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

    # Dictionary to hold histograms
    histos = {}

    # Loop over all combinations and fill histograms
    logger.info("Filling histograms")

    # # Fill the histograms.
    # n2huff.utils.read(ttree, akarr, "MissingET_size", entry_start, entry_stop)
    # h = hist.Hist(hist.axis.Regular(5, 0, 5, label = "n_photons"), storage = hist.storage.Weight())
    # h.fill(akarr["MissingET_size"][mask], weight = weight[mask])
    # h.view(flow = True)[1]  += h.view(flow = True)[0]
    # h.view(flow = True)[-2] += h.view(flow = True)[-1]
    # histos["MissingET_size"] = h
    # logger.info(f"Filled histogram for MissingET_size: {h}")

    # leading photon pt
    horizontal_mask = mask & (ak.fill_none(abs(akarr["leading_photon"].phi) < 0.5, False))
    h = hist.Hist(hist.axis.Variable([225, 250, 300, 400, 600, 1000], label = "leading_photon_pt_horizontal"), storage = hist.storage.Weight())
    h.fill(akarr["leading_photon"].pt[horizontal_mask], weight = weight[horizontal_mask])
    h.view(flow = True)[1]  += h.view(flow = True)[0]
    h.view(flow = True)[-2] += h.view(flow = True)[-1]
    histos["leading_photon_pt_horizontal"] = h
    logger.info(f"Filled histogram for leading_photon_pt_horizontal: {h}")

    vertical_mask = mask & (ak.fill_none(abs(akarr["leading_photon"].phi) > 0.5, False))
    h = hist.Hist(hist.axis.Variable([225, 250, 300, 400, 600, 1000], label = "leading_photon_pt_vertical"), storage = hist.storage.Weight())
    h.fill(akarr["leading_photon"].pt[vertical_mask], weight = weight[vertical_mask])
    h.view(flow = True)[1]  += h.view(flow = True)[0]
    h.view(flow = True)[-2] += h.view(flow = True)[-1]
    histos["leading_photon_pt_vertical"] = h
    logger.info(f"Filled histogram for leading_photon_pt_vertical: {h}")

    logger.info("Finished fill_histograms function")
    return histos