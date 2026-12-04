"""Excited neutrino, m* = 2000 GeV, Lambda = 10 TeV, f = 0, f' = 1 (qqbar2nueStarnue, nu* -> nu gamma).
50 jobs x 2000 events in data10_m2000/slice0_N/delphes.root, seeds 20001..20050.
The files are read through the symlinks delphes/slice0_N.root, because n2huff names job directories
after the file basename and 50 files all called delphes.root would share one job directory.
Cross section: mean of the Pythia sigmaGen over the 50 jobs (generate_metadata.txt, in mb -> pb).
"""
from glob import glob
import os
import uproot

main_dir = "/scratch/ucjf-atlas/plesv6am/excnu_gamma/data10_m2000"


def get_sum_of_weights_before_skimming(file):
    with uproot.open(file) as f:
        return float(f["Delphes"].num_entries)


def get_files(main_dir, ds_list):
    files = {"slice0": []}
    for ds in ds_list:
        files["slice0"] += sorted(glob(f"{main_dir}/{ds}/*.root"))
    return files


def _xs_pb():
    v = []
    for fn in glob(f"{main_dir}/slice0_*/generate_metadata.txt"):
        for line in open(fn):
            if line.startswith("XS [mb]"):
                v.append(float(line.split(":")[1]))
    return 1e9 * sum(v) / len(v) if v else float("nan")


def xs(dataset):
    return _xs_pb()


lumi = {"slice0": 101300.0}  # pb^-1, 2017 + 2018
samples = {"Sig": ["delphes"]}
