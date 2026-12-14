
from glob import glob
import uproot
from typing import List

main_dir = "/scratch/ucjf-atlas/plesv6am/excnu_gamma/data142/"

def get_sum_of_weights_before_skimming(file: str) -> float:
    output = 0.
    with uproot.open(file) as f:
        tree = f['Delphes']
        output = len(tree["Event/Event.Weight"].array())
    return output


def get_files(main_dir: str, ds_list: List[str]) -> dict[str, List[str]]:
    files = {'slice0': []}
    for ds in ds_list:
        files['slice0'] += list(glob(f"{main_dir}/{ds}/*.root*"))
    for f in files['slice0']:
        print(f"Found file: {f}")
    return files

def xs(dataset: str) -> float:
    # return 3.119e-3 # pb
    return _xs_pb()

def _xs_pb():
    v = []
    for fn in glob(f"{main_dir}/slice0_*/generate_metadata.txt"):
        for line in open(fn):
            if line.startswith("XS [mb]"):
                v.append(float(line.split(":")[1]))
    print(f"XS [pb] = {1e9 * sum(v) / len(v) if v else float('nan')}")
    return 1e9 * sum(v) / len(v) if v else float("nan")


lumi = {
    # 'slice0_0': 41500.0,
    # 'slice0_1': 59800.0,
    'slice0': 101300.0,
}

samples = {

    "Sig" : [
        'slice0_0',
        'slice0_1',
        'slice0_2',
        'slice0_3',
        'slice0_4',
        'slice0_5',
        'slice0_6',
        'slice0_7',
        'slice0_8',
        'slice0_9',
        'slice0_10',
        'slice0_11',
        'slice0_12',
        'slice0_13',
        'slice0_14',
        'slice0_15',
        'slice0_16',
        'slice0_17',
        'slice0_18',
        'slice0_19',
        'slice0_20',
        'slice0_21',
        'slice0_22',
        'slice0_23',
        'slice0_24',
        'slice0_25',
        'slice0_26',
        'slice0_27',
        'slice0_28',
        'slice0_29',
        'slice0_30',
        'slice0_31',
        'slice0_32',
        'slice0_33',
        'slice0_34',
        'slice0_35',
        'slice0_36',
        'slice0_37',
        'slice0_38',
        'slice0_39',
        'slice0_40',
        'slice0_41',
        'slice0_42',
        'slice0_43',
        'slice0_44',
        'slice0_45',
        'slice0_46',
        'slice0_47',
        'slice0_48',
        'slice0_49',
    ],
}
