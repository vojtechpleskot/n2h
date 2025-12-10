from glob import glob
import uproot
from typing import List

main_dir = "/home/plesv6am/git/n2huff/ds_test3/"

def get_sum_of_weights_before_skimming(file: str) -> float:
    output = 0.
    with uproot.open(file) as f:
        h_metadata = f['h_metadata']
        output = h_metadata.values()[7]
    return output

def get_files(main_dir: str, ds_list: List[str]) -> dict[str, List[str]]:
    files = {}
    for ds in ds_list:
        files[ds] = glob(f"{main_dir}/{ds}/*.root*")
    return files

data = ['data_r2/']

mc   = ['mc_r2/']