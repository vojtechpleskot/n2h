"""Event weights for selection_paper.py (arXiv:2511.17310). Weight function names match the selection functions.

All regions (the CRs use the same single-photon trigger and photon selection as the SR, paper Table 2):
  trigger efficiency 0.95 and photon ID/isolation efficiency 0.80 (paper Sec. 3; same as weights.py),
  2018 HCAL-hole jet veto: events with such a jet survive only in 2017 data -> weight L2017 / (L2017 + L2018).
Control regions, in addition: the leading lepton must pass the Tight ID (subleading in the dilepton CRs: Loose).
  Delphes applies one generic lepton efficiency (CMS card: electrons 0.95 for |eta| < 1.5, 0.85 up to 2.5;
  muons 0.95), taken as the Loose efficiency. The Tight ID is applied as the ratio TIGHT_OVER_LOOSE per Tight
  lepton. The paper does not quote these efficiencies; the defaults are typical CMS Run 2 values for cut-based IDs
  (electron Tight ~70% vs Loose ~90%; muon Tight ~96% vs Loose ~99.5%). Edit TIGHT_OVER_LOOSE to change them.
  The data/simulation correction factors rho deviate from unity by a few percent only (Sec. 5.1) and are not applied.
"""
import awkward as ak
import numpy as np

L2017, L2018 = 41.5, 59.8
EFF_TRIGGER, EFF_PHOTON_ID = 0.95, 0.80
TIGHT_OVER_LOOSE = {"Electron": 0.70 / 0.90, "Muon": 0.96 / 0.995}


def xs_weight(ttree, akarr, entry_start, entry_stop, sample, logger):
    return ak.Array(np.ones(len(akarr)))


def _common(akarr, logger):
    w = np.full(len(akarr), EFF_TRIGGER * EFF_PHOTON_ID)
    hole = ak.to_numpy(ak.fill_none(akarr["hcal_hole_jet"], False))
    w[hole] *= L2017 / (L2017 + L2018)
    logger.info(f"weights_paper: {hole.sum()} events with a jet in the 2018 HCAL hole")
    return w


def excnu_gamma_paper(ttree, akarr, entry_start, entry_stop, sample, logger):
    return ak.Array(_common(akarr, logger))


def _control_region(akarr, logger, flavour):
    w = _common(akarr, logger) * TIGHT_OVER_LOOSE[flavour]  # one Tight lepton in every CR
    logger.info(f"weights_paper: Tight {flavour.lower()} ID factor {TIGHT_OVER_LOOSE[flavour]:.3f}")
    return ak.Array(w)


def excnu_gamma_cr_1e(ttree, akarr, entry_start, entry_stop, sample, logger):
    return _control_region(akarr, logger, "Electron")


def excnu_gamma_cr_1mu(ttree, akarr, entry_start, entry_stop, sample, logger):
    return _control_region(akarr, logger, "Muon")


def excnu_gamma_cr_2e(ttree, akarr, entry_start, entry_stop, sample, logger):
    return _control_region(akarr, logger, "Electron")


def excnu_gamma_cr_2mu(ttree, akarr, entry_start, entry_stop, sample, logger):
    return _control_region(akarr, logger, "Muon")


# ---- NLO (MC@NLO) samples: signed event weights and nu* decay-angle correlation -------------------------------------
# The MC@NLO events have weights +-|w|: multiply by sign(w) (the dataset sum of weights is N(+) - N(-), see
# datasets_m1500_nlo.py). Pythia decays the nu* of LHE events isotropically; the factor 2 wt (= 1 + cos for photons) restores the
# correlation of Pythia's internal process (decay_angle.py, validated on the LO sample).
import sys as _sys
_sys.path.insert(0, "/home/plesv6am/excnu_gamma/m1500_nlo")
from decay_angle import decay_cos as _decay_cos
from n2huff.utils import read as _read


def _nlo_factor(ttree, akarr, entry_start, entry_stop, logger):
    _read(ttree, akarr, "Event/Event.Weight", entry_start, entry_stop)
    w = ak.to_numpy(ak.flatten(akarr["Event/Event.Weight"])).astype(float)
    sign = np.sign(w)
    _, boson, wang = _decay_cos(ttree, entry_start, entry_stop)
    logger.info(f"weights_paper NLO: {int((sign < 0).sum())} of {len(sign)} events with negative weight; "
                f"{int((boson == 22).sum())} nu* -> nu gamma decays, mean angular factor {wang[boson == 22].mean():.3f}")
    return sign * wang


def excnu_gamma_paper_nlo(ttree, akarr, entry_start, entry_stop, sample, logger):
    return excnu_gamma_paper(ttree, akarr, entry_start, entry_stop, sample, logger) * \
        _nlo_factor(ttree, akarr, entry_start, entry_stop, logger)


def _cr_nlo(flavour):
    def f(ttree, akarr, entry_start, entry_stop, sample, logger):
        return _control_region(akarr, logger, flavour) * _nlo_factor(ttree, akarr, entry_start, entry_stop, logger)
    return f


excnu_gamma_cr_1e_nlo = _cr_nlo("Electron")
excnu_gamma_cr_1mu_nlo = _cr_nlo("Muon")
excnu_gamma_cr_2e_nlo = _cr_nlo("Electron")
excnu_gamma_cr_2mu_nlo = _cr_nlo("Muon")


# ---- NLO + MadSpin sample (data21_m1500_ms): nu* -> nu gamma decayed by MadSpin with full spin correlations ------------
# Only the signed MC@NLO weight is applied; no angular reweighting. The xs (xs_pb.txt) already includes BR(nu* -> nu gamma).
def _sign(ttree, akarr, entry_start, entry_stop, logger):
    _read(ttree, akarr, "Event/Event.Weight", entry_start, entry_stop)
    w = ak.to_numpy(ak.flatten(akarr["Event/Event.Weight"])).astype(float)
    logger.info(f"weights_paper MS: {int((w < 0).sum())} of {len(w)} events with negative weight")
    return np.sign(w)


def excnu_gamma_paper_ms(ttree, akarr, entry_start, entry_stop, sample, logger):
    return excnu_gamma_paper(ttree, akarr, entry_start, entry_stop, sample, logger) * \
        _sign(ttree, akarr, entry_start, entry_stop, logger)


def _cr_ms(flavour):
    def f(ttree, akarr, entry_start, entry_stop, sample, logger):
        return _control_region(akarr, logger, flavour) * _sign(ttree, akarr, entry_start, entry_stop, logger)
    return f


excnu_gamma_cr_1e_ms = _cr_ms("Electron")
excnu_gamma_cr_1mu_ms = _cr_ms("Muon")
excnu_gamma_cr_2e_ms = _cr_ms("Electron")
excnu_gamma_cr_2mu_ms = _cr_ms("Muon")


# Cross-check on the Pythia-decayed NLO sample (data20_m1500_nlo): SR contribution of the nu* -> nu gamma channel only.
def excnu_gamma_paper_nlo_gonly(ttree, akarr, entry_start, entry_stop, sample, logger):
    _, boson, _ = _decay_cos(ttree, entry_start, entry_stop)
    return excnu_gamma_paper_nlo(ttree, akarr, entry_start, entry_stop, sample, logger) * (boson == 22)


# Complement of the MadSpin sample: nu* decays other than nu gamma (Z, contact nu f fbar), taken from the Pythia-decayed
# NLO sample data20_m1500_nlo with the same signed weight x decay-angle factor as *_nlo.
def _nong(fn):
    def f(ttree, akarr, entry_start, entry_stop, sample, logger):
        _, boson, _ = _decay_cos(ttree, entry_start, entry_stop)
        return fn(ttree, akarr, entry_start, entry_stop, sample, logger) * (boson != 22)
    return f


excnu_gamma_paper_nlo_nong = _nong(excnu_gamma_paper_nlo)
excnu_gamma_cr_1e_nlo_nong = _nong(excnu_gamma_cr_1e_nlo)
excnu_gamma_cr_1mu_nlo_nong = _nong(excnu_gamma_cr_1mu_nlo)
excnu_gamma_cr_2e_nlo_nong = _nong(excnu_gamma_cr_2e_nlo)
excnu_gamma_cr_2mu_nlo_nong = _nong(excnu_gamma_cr_2mu_nlo)


# LO Pythia sample (data10_m1500): only the nu* -> nu gamma decays (reference for npchain's forced-decay Pythia run).
def _gonly_lo(fn):
    def f(ttree, akarr, entry_start, entry_stop, sample, logger):
        _, boson, _ = _decay_cos(ttree, entry_start, entry_stop)
        return fn(ttree, akarr, entry_start, entry_stop, sample, logger) * (boson == 22)
    return f


excnu_gamma_paper_gonly_lo = _gonly_lo(excnu_gamma_paper)
excnu_gamma_cr_1e_gonly_lo = _gonly_lo(excnu_gamma_cr_1e)
excnu_gamma_cr_1mu_gonly_lo = _gonly_lo(excnu_gamma_cr_1mu)
excnu_gamma_cr_2e_gonly_lo = _gonly_lo(excnu_gamma_cr_2e)
excnu_gamma_cr_2mu_gonly_lo = _gonly_lo(excnu_gamma_cr_2mu)
