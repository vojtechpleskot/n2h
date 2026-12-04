"""Event selection of CMS SUS-23-016 mono-photon, arXiv:2511.17310, on Delphes CMS output.

Selection functions (set analysis.selection_function in the n2huff config):
  excnu_gamma_paper      signal region (Table 1, Sec. 3)
  excnu_gamma_cr_1e      single-electron CR, W(->e nu)+gamma   (Table 2, Sec. 3)
  excnu_gamma_cr_1mu     single-muon CR,     W(->mu nu)+gamma
  excnu_gamma_cr_2e      dielectron CR,      Z(->ee)+gamma
  excnu_gamma_cr_2mu     dimuon CR,          Z(->mumu)+gamma
Every function stores akarr["leading_photon"] (for the horizontal/vertical split in histograms.py) and
akarr["hcal_hole_jet"] (2018 HCAL-hole veto, applied as a weight in weights_paper.py).

SR, differences w.r.t. selection.py (used for the m* = 2 TeV sample in data9):
  * pTmiss > 200 GeV is applied (it is commented out in selection.py),
  * the lepton veto uses Delta R(lepton, photon) > 0.5 as in the paper (selection.py uses Delta phi),
  * jets in the 2018 HCAL hole (-1.57 < phi < -0.87, -3.0 < eta < -1.3, pT > 30 GeV) are flagged.

CRs: photon and trigger requirements as in the SR. Leptons are the Delphes Electron/Muon collections (their
efficiencies are in the card; there is no separate Loose/Tight ID in Delphes), with Delta R(lepton, photon) > 0.5
as in the SR lepton veto, |eta| < 2.5 (e) / 2.4 (mu).
  single lepton: exactly one lepton of the flavour with pT > 10 GeV, and it has pT > 30 GeV; no lepton of the other
                 flavour with pT > 10 GeV; mT(lepton, pTmiss) < 160 GeV; pTmiss > 50 GeV for the electron CR only.
  dilepton     : exactly two leptons of the flavour with pT > 10 GeV, opposite charge, leading pT > 30 GeV;
                 no lepton of the other flavour; 60 < m_ll < 120 GeV.
  recoil U = pTmiss + sum of the selected lepton pT; U takes the role of pTmiss in every SR requirement
  (paper: "U must satisfy identical requirements to those for the pTmiss in the SR"):
  |U| > 200 GeV, Delta phi(photon, U) > 0.5, E_T^gamma / |U| < 1.4, and Delta phi(jet, U) > 0.5 for the 4
  leading jets. Jets within Delta R < 0.4 of a selected lepton are removed first (Delphes clusters electrons into
  jets). Set JET_DPHI_WRT = "met" to use pTmiss instead of U in the jet Delta phi (Table 2 reads
  "Delta phi(jet, pTmiss): same as SR").
Photon ID/isolation, halo and trigger efficiencies cannot be emulated in Delphes and are applied as weights.
"""
import awkward as ak
import numpy as np
import vector
from n2huff.utils import read

vector.register_awkward()

JET_DPHI_WRT = "recoil"  # "recoil" or "met", jet Delta phi reference in the CRs
LEP_ETA = {"Electron": 2.5, "Muon": 2.4}
OTHER = {"Electron": "Muon", "Muon": "Electron"}


def _collection(ttree, akarr, name, entry_start, entry_stop, extra=("PT", "Eta", "Phi")):
    for v in extra:
        read(ttree, akarr, f"{name}/{name}.{v}", entry_start, entry_stop)
    return {v: akarr[f"{name}/{name}.{v}"] for v in extra}


def _met(ttree, akarr, entry_start, entry_stop):
    m = _collection(ttree, akarr, "MissingET", entry_start, entry_stop, ("MET", "Phi"))
    return ak.zip({"pt": m["MET"][:, 0], "phi": m["Phi"][:, 0]}, with_name="Momentum2D")


def _leading_photon(ttree, akarr, entry_start, entry_stop):
    p = _collection(ttree, akarr, "Photon", entry_start, entry_stop, ("PT", "Eta", "Phi", "E"))
    photons = ak.zip({"pt": p["PT"], "eta": p["Eta"], "phi": p["Phi"], "energy": p["E"]}, with_name="Momentum4D")
    sel = photons[(photons.pt > 225.) & (abs(photons.eta) < 1.44)]
    leading_photon = ak.firsts(sel[ak.argmax(sel.pt, axis=1, keepdims=True)])
    akarr["leading_photon"] = leading_photon
    return leading_photon


def _jets(ttree, akarr, entry_start, entry_stop):
    j = _collection(ttree, akarr, "Jet", entry_start, entry_stop, ("PT", "Eta", "Phi", "Mass"))
    jets = ak.zip({"pt": j["PT"], "eta": j["Eta"], "phi": j["Phi"], "mass": j["Mass"]}, with_name="Momentum4D")
    jets = jets[(jets.pt > 30.) & (abs(jets.eta) < 5.)]
    akarr["hcal_hole_jet"] = ak.any((jets.phi > -1.57) & (jets.phi < -0.87) & (jets.eta > -3.0) & (jets.eta < -1.3),
                                    axis=1)
    return jets[ak.argsort(jets.pt, axis=1, ascending=False)]


def _leptons(ttree, akarr, entry_start, entry_stop, name, leading_photon):
    """Leptons with pT > 10 GeV, |eta| < 2.5/2.4 and Delta R > 0.5 from the photon, sorted by pT (photon-less events: empty)."""
    l = _collection(ttree, akarr, name, entry_start, entry_stop, ("PT", "Eta", "Phi", "Charge"))
    leps = ak.zip({"pt": l["PT"], "eta": l["Eta"], "phi": l["Phi"], "mass": ak.zeros_like(l["PT"]),
                   "charge": l["Charge"]}, with_name="Momentum4D")
    keep = (leps.pt > 10.) & (abs(leps.eta) < LEP_ETA[name]) & ak.fill_none(leps.deltaR(leading_photon) > 0.5, False)
    leps = leps[keep]
    return leps[ak.argsort(leps.pt, axis=1, ascending=False)]


def _photon_and_axis(mask, leading_photon, axis, jets):
    """SR requirements with `axis` (pTmiss in the SR, recoil U in the CRs) in the role of pTmiss."""
    mask = mask & ~ak.is_none(leading_photon)
    mask = mask & (axis.pt > 200.)
    mask = mask & ak.fill_none(leading_photon.pt / axis.pt < 1.4, False)
    mask = mask & ak.fill_none(abs(leading_photon.deltaphi(axis)) > 0.5, False)
    return mask


def _jet_dphi(mask, jets, axis):
    lead4 = jets[:, :4]
    return mask & ak.fill_none(ak.all(abs(lead4.deltaphi(axis)) > 0.5, axis=1), True)


def excnu_gamma_paper(ttree, akarr, entry_start, entry_stop, sample, logger):
    logger.info("In excnu_gamma_paper (arXiv:2511.17310 SR selection)")
    mask = ak.Array([True] * len(akarr))
    met = _met(ttree, akarr, entry_start, entry_stop)
    leading_photon = _leading_photon(ttree, akarr, entry_start, entry_stop)
    mask = _photon_and_axis(mask, leading_photon, met, None)
    jets = _jets(ttree, akarr, entry_start, entry_stop)
    mask = _jet_dphi(mask, jets, met)
    for lep in ("Electron", "Muon"):
        l = _collection(ttree, akarr, lep, entry_start, entry_stop)
        leps = ak.zip({"pt": l["PT"], "eta": l["Eta"], "phi": l["Phi"], "mass": ak.zeros_like(l["PT"])},
                      with_name="Momentum4D")
        veto = ak.any((leps.pt > 10.) & (leps.deltaR(leading_photon) > 0.5), axis=1)
        mask = mask & ~ak.fill_none(veto, True)
    logger.info(f"excnu_gamma_paper: {ak.sum(mask)} of {len(mask)} events pass")
    return mask


def _control_region(ttree, akarr, entry_start, entry_stop, logger, flavour, n_lep):
    tag = f"cr_{n_lep}{'e' if flavour == 'Electron' else 'mu'}"
    logger.info(f"In excnu_gamma_{tag} (arXiv:2511.17310 {'single' if n_lep == 1 else 'double'}-{flavour.lower()} CR)")
    mask = ak.Array([True] * len(akarr))
    met = _met(ttree, akarr, entry_start, entry_stop)
    leading_photon = _leading_photon(ttree, akarr, entry_start, entry_stop)
    leps = _leptons(ttree, akarr, entry_start, entry_stop, flavour, leading_photon)
    others = _leptons(ttree, akarr, entry_start, entry_stop, OTHER[flavour], leading_photon)

    mask = mask & (ak.num(leps) == n_lep) & (ak.num(others) == 0)
    leps = ak.pad_none(leps, 2)
    l1, l2 = leps[:, 0], leps[:, 1]
    mask = mask & ak.fill_none(l1.pt > 30., False)
    if n_lep == 1:
        lep_sum = ak.zip({"pt": l1.pt, "phi": l1.phi}, with_name="Momentum2D")
        mt = np.sqrt(2. * met.pt * l1.pt * (1. - np.cos(l1.deltaphi(met))))
        mask = mask & ak.fill_none(mt < 160., False)
        if flavour == "Electron":
            mask = mask & (met.pt > 50.)
    else:
        mask = mask & ak.fill_none(l1.charge * l2.charge < 0, False)
        ll = l1 + l2
        mask = mask & ak.fill_none((ll.mass > 60.) & (ll.mass < 120.), False)
        lep_sum = ak.zip({"pt": ll.pt, "phi": ll.phi}, with_name="Momentum2D")
    recoil = met + ak.zip({"pt": ak.fill_none(lep_sum.pt, 0.), "phi": ak.fill_none(lep_sum.phi, 0.)},
                          with_name="Momentum2D")
    akarr["recoil"] = recoil

    mask = _photon_and_axis(mask, leading_photon, recoil, None)
    jets = _jets(ttree, akarr, entry_start, entry_stop)
    sel = leps[~ak.is_none(leps, axis=1)]
    jet, lep = ak.unzip(ak.cartesian([jets, sel], axis=1, nested=True))  # [event][jet][lepton]
    near = ak.any(jet.deltaR(lep) < 0.4, axis=2)
    jets = jets[~ak.fill_none(near, False)]
    mask = _jet_dphi(mask, jets, recoil if JET_DPHI_WRT == "recoil" else met)
    # events without a selected photon have no lepton collection (Delta R to the photon is None): they fail
    mask = ak.values_astype(ak.fill_none(mask, False), bool)

    logger.info(f"excnu_gamma_{tag}: {ak.sum(mask)} of {len(mask)} events pass")
    return mask


def excnu_gamma_cr_1e(ttree, akarr, entry_start, entry_stop, sample, logger):
    return _control_region(ttree, akarr, entry_start, entry_stop, logger, "Electron", 1)


def excnu_gamma_cr_1mu(ttree, akarr, entry_start, entry_stop, sample, logger):
    return _control_region(ttree, akarr, entry_start, entry_stop, logger, "Muon", 1)


def excnu_gamma_cr_2e(ttree, akarr, entry_start, entry_stop, sample, logger):
    return _control_region(ttree, akarr, entry_start, entry_stop, logger, "Electron", 2)


def excnu_gamma_cr_2mu(ttree, akarr, entry_start, entry_stop, sample, logger):
    return _control_region(ttree, akarr, entry_start, entry_stop, logger, "Muon", 2)
