"""Excited neutrino m* = 1500 GeV, Lambda = 10 TeV, f = 0, f' = 1, at NLO QCD:
MadGraph5_aMC@NLO 3.5.9 (model excnu_nlo: Pythia's contact interaction via a 100 TeV colour-singlet vector, NNPDF3.1 NLO),
MC@NLO events with nu* -> nu gamma decayed by MadSpin (model excnu_nlo_dip, full spin correlations), showered by Pythia 8 (generate_lhe), Delphes CMS. 50 x 2000 events in
data21_m1500_ms/slice0_N, read through the symlinks delphes/slice0_N.root (unique basenames for n2huff job dirs).
Events carry signed MC@NLO weights (Event.Weight): the sum of weights is the signed sum, and the weight functions
*_ms in weights_paper.py multiply by sign(Event.Weight) (all |w| are equal in MC@NLO).
Cross section: total NLO cross section (MadGraph) x BR(nu* -> nu gamma) of Pythia (0.204), stored in main_dir/xs_pb.txt.
"""
from glob import glob
import uproot

main_dir = "/scratch/ucjf-atlas/plesv6am/excnu_gamma/data21_m1500_ms"


def get_sum_of_weights_before_skimming(file):
    """Signed sum of event weights normalised to |w| = 1 (MC@NLO: all |w| equal): N(w > 0) - N(w < 0)."""
    with uproot.open(file) as f:
        w = f["Delphes"]["Event/Event.Weight"].array(library="np")
    w = w.astype(float).ravel() if w.dtype != object else __import__("numpy").concatenate(w).astype(float)
    return float((w / abs(w)).sum())


def get_files(main_dir, ds_list):
    files = {"slice0": []}
    for ds in ds_list:
        files["slice0"] += sorted(glob(f"{main_dir}/{ds}/*.root"))
    return files


def xs(dataset):
    return float(open(f"{main_dir}/xs_pb.txt").read().split()[0])


lumi = {"slice0": 101300.0}  # pb^-1, 2017 + 2018
samples = {"Sig": ["delphes"]}
