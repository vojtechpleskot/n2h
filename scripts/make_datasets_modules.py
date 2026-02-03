# Script to prepare datasets modules from a list of output datasets made by the xTauFramework.
# The output datasets have to be downloaded from the panda monitoring webpages, e.g.:
#
#   Zmumu (gta233)
#   Bulk production: https://prodtask-dev.cern.ch/ng/analysis-request/67203
#   
#   Gamma (gta235)
#   Template: https://bigpanda.cern.ch/task/47931500/
#   Bulk production: https://prodtask-dev.cern.ch/ng/analysis-request/67198
#   
#   Wmunu (gta236)
#   Template: https://bigpanda.cern.ch/task/47931458/
#   Bulk production: https://prodtask-dev.cern.ch/ng/analysis-request/67199
#   
#   ttbar (gta237)
#   Template: https://bigpanda.cern.ch/task/47931389/
#   Bulk production: https://prodtask-dev.cern.ch/ng/analysis-request/67200
#   
#   MJ (gta238)
#   Template: https://bigpanda.cern.ch/task/47930970/
#   Bulk production: https://prodtask-dev.cern.ch/ng/analysis-request/67202
#
# To download them, go to each webpage, click on the "Tasks" tab, wait a while for the button
# "Show output datasets" to appear, click on it, then click "Copy to clipboard".
# Paste the content in a text file.
# ------------------------------------------------
# An alternative way of getting the datasets is to use the listJobs.py script from
# https://gitlab.cern.ch/scheiric/PandaScripts/
# listJobs.py is a command line tool, a wrapper around pbook.
# To run it, first set up the Panda environment:
#   setupATLAS
#   lsetup panda
# Create the voms proxy if not already done:
#   voms-proxy-init -voms atlas --valid 96:00
# Then run listJobs.py with the appropriate arguments to get the datasets list, e.g.:
#   python ~/git/PandaScripts/listJobs.py --nDays 200 --taskNameWildcard "user.*gta233*" -u "Iacopo Longarini" --limit=100000  -hi -hid -hs -hn > zmm.txt
#   python ~/git/PandaScripts/listJobs.py --nDays 200 --taskNameWildcard "user.*gta235*" -u "Riley Matthew Gleason" --limit=100000 -hi -hid -hs -hn > gamma.txt
#   python ~/git/PandaScripts/listJobs.py --nDays 200 --taskNameWildcard "user.*gta236*" -u "Riley Matthew Gleason" --limit=100000 -hi -hid -hs -hn > wmunu.txt
#   python ~/git/PandaScripts/listJobs.py --nDays 200 --taskNameWildcard "user.*gta237*" -u "Riley Matthew Gleason" --limit=100000  -hi -hid -hs -hn > ttbar.txt
#   python ~/git/PandaScripts/listJobs.py --nDays 200 --taskNameWildcard "user.*gta238*" -u "Iacopo Longarini" --limit=100000 -hi -hid -hs -hn > mj.txt
# To get a nice human-readable output, highlighting done, finished, broken etc. jobs, do e.g.:
#   python ~/git/PandaScripts/listJobs.py --nDays 200 --taskNameWildcard "user.*gta238*" -u "Iacopo Longarini" --limit=100000
# Filter all tasks that are not done, used the -hd option.
# -----------
# HOW TO RUN EXAMPLES
# --------------------------------
# python scripts/make_datasets_modules.py --run2 --run3 -ibp
# python scripts/make_datasets_modules.py -i /work/ucjf-atlas/plesv6am/data_fttf_rel22/zmm/zmunu_run3.txt -f gta233 -fn zmm --run2 -ibp
# python /home/plesv6am/git/n2huff/scripts/make_datasets_modules.py -ilj --run2 --run3 -i gamma_il.txt gamma.txt mj.txt ttbar.txt wmunu_il.txt wmunu.txt zmm.txt -o output --remove_duplicates # After running this, I replaced wmunu data24 made by ilongari (140 failed jobs as of 21.1.2026) with the one made by rgleason (10 failed jobs), which is more complete.

import argparse
import inspect
import pprint
from typing import List
import re

# Argument parser.
parser = argparse.ArgumentParser()
parser.add_argument('-i', '--input_files', type = str, nargs = '+',
                    default = '/scratch/ucjf-atlas/plesv6am/ftf/tmp/all_sorted.txt'.split(),
                    help = 'Path to the input text file(s) containing the list of output datasets. One or more files can be provided separated by spaces. E.g. `-i file1.txt file2.txt`. If multiple files are provided, their contents will be added together.')
parser.add_argument('-ibp', '--ibigpanda', action = 'store_true', help = 'If set, read the datasets from BigPanda output text files.')
parser.add_argument('-ilj', '--ilistjobs', action = 'store_true', help = 'If set, read the datasets from listJobs output text files.')
parser.add_argument('-o', '--output_dir', type = str,
                    default = 'src/custom/',
                    help = 'Path to the output directory where the Python modules will be created.')
parser.add_argument('-f', '--filters', type = str, nargs = '+',
                    default = 'gta233 gta235 gta236 gta237 gta238'.split(),
                    help = 'Space-separated list of filters to apply to the datasets. E.g. `-f gta233 gta235 gta236 gta237 gta238`. For each filter and each run, a separate output module will be created.')
parser.add_argument('-fn', '--filter_names', type = str, nargs = '+',
                    default = 'zmm gamma wmunu ttbar mj'.split(),
                    help = 'Space-separated list of names corresponding to the filters. E.g. `-fn zmm gamma wmunu ttbar mj`. The length of this list has to match the length of the filters list.')
parser.add_argument('--run2', action = 'store_true', help = 'If set, create also a Run 2 datasets module.')
parser.add_argument('--run3', action = 'store_true', help = 'If set, create also a Run 3 datasets module.')
parser.add_argument('-dsmd', '--ds_storage_dir', type = str,
                    default = '/scratch/ucjf-atlas/plesv6am/ftf/',
                    help = 'Path to the directory where the datasets are stored on the local machine or cluster. This path will be copied to each datasets module.')
parser.add_argument('-r2r', '--run2_rtags', type = str, nargs = '+',
                    default = 'r13167 r14859 r13144 r14860 r13145 r14861'.split(),
                    help = 'Space-separated list of Run 2 rtags to include in the Run 2 datasets module. E.g. `-r2 r13167 r14859 r13144 r14860 r13145 r14861`.')
parser.add_argument('-r3r', '--run3_rtags', type = str, nargs = '+',
                    default = 'r14622 r15540 r14799 r15224 r15530 r16083'.split(),
                    help = 'Space-separated list of Run 3 rtags to include in the Run 3 datasets module. E.g. `-r3 r14622 r15540 r14799 r15224 r15530 r16083`.')
parser.add_argument('-r2d', '--run2_data', type = str, nargs = '+',
                    default = 'data15_13TeV data16_13TeV data17_13TeV data18_13TeV'.split(),
                    help = 'Space-separated list of Run 2 data periods to include in the Run 2 datasets module. E.g. `-r2d data15_13TeV data16_13TeV data17_13TeV data18_13TeV`.')
parser.add_argument('-r3d', '--run3_data', type = str, nargs = '+',
                    default = 'data22_13p6TeV data23_13p6TeV data24_13p6TeV data25_13p6TeV data26_13p6TeV'.split(),
                    help = 'Space-separated list of Run 3 data periods to include in the Run 3 datasets module. E.g. `-r3d data22_13p6TeV data23_13p6TeV data24_13p6TeV data25_13p6TeV data26_13p6TeV`.')
parser.add_argument('-rd', '--remove_duplicates', action = 'store_true',
                    help = 'If set, remove duplicate dataset names from the final datasets list.' \
                    'This option needs to be reimplemented for each new use case.' \
                    'Currently, it replaces samples produced by user.rgleason with the same (but more complete) samples produced by user.ilongari.' \
                    'Affected productions are gta235 (gamma) and gta236 (wmunu).')
args = parser.parse_args()

# Check if args.filters and args.filter_names have the same length.
if len(args.filters) != len(args.filter_names):
    raise ValueError("The length of --filters and --filter_names has to be the same.")

# Read the input file and filter it - keep only names ending with '_FT/' or '_FT'.
def read_datasets_bigpanda(input_files: List[str]) -> List[str]:
    datasets = []
    for input_file in input_files:
        with open(input_file, 'r') as f:
            for line in f.readlines():
                line = line.strip()
                if line.endswith('_FT/'):
                    datasets.append(line[:-1])  # Remove trailing '/'
                elif line.endswith('_FT'):
                    datasets.append(line)
    return sorted(datasets)

# Remove duplicates from the datasets list.
# See the help message of --remove_duplicates for more details.
def remove_duplicates(datasets: List[str]) -> List[str]:
    unique_datasets = []
    for ds in datasets:
        if 'user.rgleason' in ds:
            # Skip this dataset if a corresponding user.ilongari dataset exists.
            corresponding_ds = ds.replace('user.rgleason', 'user.ilongari')
            if corresponding_ds in datasets:
                print(f"Removing duplicate dataset: {ds}\n   - Keeping {corresponding_ds}")
                continue
        unique_datasets.append(ds)
    return unique_datasets

# Helper function to remove ANSI escape sequences from a string.
# Needed by read_datasets_listjobs().
def remove_ansi_escape_sequences(text):
    # This regex matches the standard ANSI escape sequences
    ansi_escape = re.compile(r'\x1b\[[0-9;]*m')
    return ansi_escape.sub('', text)

# Read the input file and filter it.
# Keep all names containing all the following substrings:
#  - 'user'
#  - 'DAOD'
#  - one of the filter words
#  - one of the rtags or one of the data words
# Any trailing '/' is removed, and '_FT' is added to the end if not already present.
def read_datasets_listjobs(input_files: List[str]) -> List[str]:
    datasets = []
    for input_file in input_files:
        with open(input_file, 'r') as f:
            for line in f.readlines():
                line = line.strip()
                passes = True
                if 'user' not in line: passes = False
                if 'DAOD' not in line: passes = False
                if not any(filter in line for filter in args.filters): passes = False
                if not (any(rtag in line for rtag in args.run2_rtags) or
                        any(rtag in line for rtag in args.run3_rtags) or
                        any(data in line for data in args.run2_data) or
                        any(data in line for data in args.run3_data)):
                    passes = False
                if passes:
                    line = remove_ansi_escape_sequences(line)  # Remove color codes
                    if line.endswith('/'):
                        line = line[:-1]  # Remove trailing '/'
                    if not line.endswith('_FT'):
                        line = line + '_FT'
                    datasets.append(line)
    # Remove duplicates if requested.
    if args.remove_duplicates:
        datasets = remove_duplicates(datasets)
    return sorted(datasets)

if args.ibigpanda and args.ilistjobs:
    raise ValueError("The options --ibigpanda and --ilistjobs cannot be used together.")
elif args.ibigpanda:
    datasets = read_datasets_bigpanda(args.input_files)
elif args.ilistjobs:
    datasets = read_datasets_listjobs(args.input_files)
else:
    raise ValueError("Either --ibigpanda (-ibp) or --ilistjobs (-ilj) has to be specified.")

# Save the names in `datasets` into a file, which will be used for downloading the datasets.
with open(f"{args.output_dir}/datasets_list.txt", 'w') as f:
    for ds in datasets:
        f.write(f"{ds}\n")


####################################################
# Code to copy to each datasets module file.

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

lumi = {
  'r13167' : 36646.74, # 15+16, pb-1
  'r14859' : 36646.74, # 15+16, pb-1

  'r13144' : 44630.6, # 17, pb-1
  'r14860' : 44630.6, # 17, pb-1
  
  'r13145' : 58791.6, # 18, pb-1
  'r14861' : 58791.6, # 18, pb-1

  'r14622' : 26328.8, # 22, pb-1
  'r15540' : 26328.8, # 22, pb-1
   
  'r14799' : 25204.3, # 23, pb-1
  'r15224' : 25204.3, # 23, pb-1
  'r15530' : 25204.3, # 23, pb-1
   
  'r16083': 109400.0, # 24, pb-1
}
####################################################

def create_datasets_module(filter: str, filter_name: str, run2: bool = False, run3: bool = False) -> None:
    module_name = f"{args.output_dir}/datasets_{filter_name}_{'run2' if run2 else 'run3' if run3 else ''}.py"
    with open(module_name, 'w') as f:

        # Write header
        f.write(f"""
from glob import glob
import uproot
from typing import List

main_dir = "{args.ds_storage_dir}"

{inspect.getsource(get_sum_of_weights_before_skimming)}

{inspect.getsource(get_files)}

lumi = {pprint.pformat(lumi, indent=4)}

samples = {{

    "Data"    : {pprint.pformat(filter_datasets_data(filter, run2, run3), indent = 4)},

    "RealTau" : {pprint.pformat(filter_datasets_mc  (filter, run2, run3), indent = 4)},

}}
""")
    return

def filter_datasets_data(filter: str, run2: bool = False, run3: bool = False) -> List[str]:
    filtered_datasets = []
    for ds in datasets:
        if filter in ds:
            if run2 and any(data in ds for data in args.run2_data):
                filtered_datasets.append(ds)
            if run3 and any(data in ds for data in args.run3_data):
                filtered_datasets.append(ds)
    return sorted(filtered_datasets)

def filter_datasets_mc(filter: str, run2: bool = False, run3: bool = False) -> List[str]:
    filtered_datasets = []
    for ds in datasets:
        if filter in ds:
            if run2 and any(rtag in ds for rtag in args.run2_rtags):
                filtered_datasets.append(ds)
            if run3 and any(rtag in ds for rtag in args.run3_rtags):
                filtered_datasets.append(ds)
    return sorted(filtered_datasets)

# Create datasets modules based on the provided filters.
for filter, filter_name in zip(args.filters, args.filter_names):
    if args.run2:
        create_datasets_module(filter, filter_name, run2 = True, run3 = False)
    if args.run3:
        create_datasets_module(filter, filter_name, run2 = False, run3 = True)