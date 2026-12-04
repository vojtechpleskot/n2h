import awkward as ak
import numpy as np
import vector
from n2huff.utils import read_vector, read, data_periods, read_run_number

vector.register_awkward()

def excnu_gamma(ttree, akarr, entry_start, entry_stop, sample, logger):
    """A basic selection function, implementing common selections used in multiple regions.

    Returns
    -------
    mask : ak.Array
        A boolean mask indicating which events pass the basic selection.    
    """

    logger.info("In the basic_selection function")

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # MET
    logger.info(f"Reading MissingET/MissingET.MET and applying >= 200 selection")
    read(ttree, akarr, "MissingET/MissingET.MET", entry_start, entry_stop)
    read(ttree, akarr, "MissingET/MissingET.Phi", entry_start, entry_stop)
    met = ak.zip({
        "pt":      akarr["MissingET/MissingET.MET"][:, 0],
        "phi":     akarr["MissingET/MissingET.Phi"][:, 0],
    }, with_name="Momentum2D")
    # mask = mask & (met.pt >= 200.)
    # logger.info(f"MET phi: {akarr["MissingET/MissingET.Phi"]}")
    read(ttree, akarr, "Jet/Jet.PT", entry_start, entry_stop)
    mmet = akarr["Jet/Jet.PT"]
    logger.info(f"MET: {mmet}")

    # Select the leading pt photon.
    logger.info(f"Reading Photon variables and selecting the leading pt photon")
    read(ttree, akarr, "Photon/Photon.PT" , entry_start, entry_stop)
    read(ttree, akarr, "Photon/Photon.Eta", entry_start, entry_stop)
    read(ttree, akarr, "Photon/Photon.Phi", entry_start, entry_stop)
    read(ttree, akarr, "Photon/Photon.E", entry_start, entry_stop)
    photons = ak.zip({
        "pt":      akarr["Photon/Photon.PT"],
        "eta":     akarr["Photon/Photon.Eta"],
        "phi":     akarr["Photon/Photon.Phi"],
        "energy":  akarr["Photon/Photon.E"],
    }, with_name="Momentum4D")
    photons_mask = (photons.pt >= 225.) & (abs(photons.eta) < 1.44)

    # At least one Photon with PT >= 225 and |Eta| < 1.44
    selected_photons = photons[photons_mask]
    imax = ak.argmax(selected_photons.pt, axis=1, keepdims=True)
    leading_photon = ak.firsts(selected_photons[imax])
    mask = mask & (~ak.is_none(leading_photon))
    akarr["leading_photon"] = leading_photon

    # Photon_PT/MET < 1.4
    logger.info(f"Applying Photon_PT/MET < 1.4 selection")
    cut = (leading_photon.pt / met.pt) < 1.4
    mask = mask & (ak.fill_none(cut, False))

    # Delta Phi between the leading photon and the MET > 0.5
    logger.info(f"Applying Delta Phi between the leading photon and the MET > 0.5 selection")
    cut = abs(leading_photon.deltaphi(met)) > 0.5
    mask = mask & (ak.fill_none(cut, False))
    

    # Use jets with PT > 30 and |Eta| < 5.0.
    # Use at most 4 of them, those with the highest PT.
    logger.info(f"Reading Jet variables and applying the Jet selection")
    read(ttree, akarr, "Jet/Jet.PT" , entry_start, entry_stop)
    read(ttree, akarr, "Jet/Jet.Eta", entry_start, entry_stop)
    read(ttree, akarr, "Jet/Jet.Phi", entry_start, entry_stop)
    read(ttree, akarr, "Jet/Jet.Mass", entry_start, entry_stop)

    jets = ak.zip({
        "pt":      akarr["Jet/Jet.PT"],
        "eta":     akarr["Jet/Jet.Eta"],
        "phi":     akarr["Jet/Jet.Phi"],
        "mass":    akarr["Jet/Jet.Mass"],
    }, with_name="Momentum4D")
    selected_jets = jets[
        (jets.pt > 30) &
        (abs(jets.eta) < 5)
    ]
    leading_jets = selected_jets[
        ak.argsort(selected_jets.pt, axis=1, ascending=False)
    ][:, :4]

    # Delta Phi between MET and each of the leading jets > 0.5
    logger.info(f"Applying Delta Phi between MET and each of the leading jets > 0.5 selection")
    cut = ak.all(abs(leading_jets.deltaphi(met)) > 0.5, axis=1)
    mask = mask & (ak.fill_none(cut, True))

    # Read the electron variables and apply the electron selection.
    logger.info(f"Reading Electron variables and applying the Electron selection")
    read(ttree, akarr, "Electron/Electron.PT" , entry_start, entry_stop)
    read(ttree, akarr, "Electron/Electron.Eta", entry_start, entry_stop)
    read(ttree, akarr, "Electron/Electron.Phi", entry_start, entry_stop)
    electrons = ak.zip({
        "pt":      akarr["Electron/Electron.PT"],
        "eta":     akarr["Electron/Electron.Eta"],
        "phi":     akarr["Electron/Electron.Phi"],
        "mass":    ak.zeros_like(akarr["Electron/Electron.PT"]),
    }, with_name="Momentum4D")
    selected_electrons = electrons[
        (electrons.pt > 10) &
        (abs(electrons.deltaphi(leading_photon)) > 0.5)
    ]
    # No electrons with PT > 10 and Delta Phi between the leading photon and the electron > 0.5
    cut = ak.sum(selected_electrons.pt, axis=1) == 0
    mask = mask & (ak.fill_none(cut, False))

    # Read the muon variables and apply the muon selection.
    logger.info(f"Reading Muon variables and applying the Muon selection")
    read(ttree, akarr, "Muon/Muon.PT" , entry_start, entry_stop)
    read(ttree, akarr, "Muon/Muon.Eta", entry_start, entry_stop)
    read(ttree, akarr, "Muon/Muon.Phi", entry_start, entry_stop)
    muons = ak.zip({
        "pt":      akarr["Muon/Muon.PT"],
        "eta":     akarr["Muon/Muon.Eta"],
        "phi":     akarr["Muon/Muon.Phi"],
        "mass":    ak.zeros_like(akarr["Muon/Muon.PT"]),
    }, with_name="Momentum4D")
    selected_muons = muons[
        (muons.pt > 10) &
        (abs(muons.deltaphi(leading_photon)) > 0.5)
    ]
    # No muons with PT > 10 and Delta Phi between the leading photon and the muon > 0.5
    cut = ak.sum(selected_muons.pt, axis=1) == 0
    mask = mask & (ak.fill_none(cut, False))


    logger.info("Finished excnu_gamma selection function")
    return mask
