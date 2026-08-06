# n2huff

This tool reads NTuples and creates histograms needed as input for the `ufftools` package.
The meaning of the name `n2huff` is "NTuples to Histograms UFF".

# Installation

The instructions below are for a CERN `lxplus` machine using `eos` and for a local machine.

## Python installation

You don't need to install Python on CERN `lxplus`, as several versions of Python are already available there.

On a local machine or a different computing cluster, you can install the suitable python version e.g. using `pyenv`, if needed:
```bash
export PYENV_ROOT="/home/${USER}/.pyenv" # You can change the variable `PYENV_ROOT` to your preferred location.
git clone https://github.com/pyenv/pyenv.git "${PYENV_ROOT}"
export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init --path)"
eval "$(pyenv init -)"
version="3.12.9" # This is just an example version.
pyenv install ${version}
```

## Package download

Clone the repository and navigate to the directory:
```bash
folder="/eos/user/${USER:0:1}/${USER}/uff/"
```
**Note:** You can change the variable `folder` to your preferred location.
However, it is recommended to use an EOS folder on CERN `lxplus`, as the output of the textual fit jobs output can be large, and EOS provides a reliable storage solution.
On a machine different from CERN `lxplus`, do e.g.:
```bash
folder="/home/${USER}/uff/"
```

Consequently:
```bash
mkdir -p ${folder}
cd ${folder}
git clone https://gitlab.cern.ch/atlas-perf-tau/faketau/n2huff.git
cd n2huff
```

## Python virtual environment

On CERN `lxplus`:
```bash
/usr/bin/python3 -m venv venv
```

If you installed Python using `pyenv` on a different machine:
```bash
${PYENV_ROOT}/versions/${version}/bin/python -m venv venv
```

Then activate the virtual environment:
```bash
source venv/bin/activate
```

## Package installation

Install the package in editable mode:
```bash
pip install -e .
```

## Test run

```bash
cd "/eos/user/${USER:0:1}/${USER}/uff/n2huff" # or whatever path you used for the n2huff package
python n2h.py --config-name config_test
```
**Note:** You might take config_test.yaml as a starting point for your own configuration file, see [Configuration](#configuration).


## In the future shell sessions

Just activate the virtual environment:
```bash
cd "/eos/user/${USER:0:1}/${USER}/uff/n2huff" # or whatever path you used for the n2huff package
source venv/bin/activate
```

## Test submission to HTCondor from `lxplus`

`n2huff` supports submission of the jobs to HTCondor.
If you do it from `lxplus`, then it is highly recommended to do it from an EOS folder, as the textual output of the jobs can be large.
Before running the fit, you need to do:
```bash
module load lxbatch/eossubmit
```
When you are done, you might want to unload the module:
```bash
module unload lxbatch/eossubmit
```
See the [Batch Docs](https://batchdocs.web.cern.ch/local/eossubmit.html) page for more information.

Then, run `n2h.py` as you would normally do, just setting scheduler to `htcondor` and modifying other `submit` parameters as needed.
```bash
python n2h.py --config-name config_test submit.scheduler=htcondor
```

You can steer the jobs using the `condor_q` command.
When the fit jobs finish, rerun the `n2h.py` script with the same configuration (just the `submit` section is irrelevant now), but specifying the output folder from the previous run:
```bash
python n2h.py --config-name config_test hydra.run.dir=outputs/2025-06-11/17-40-04/
```
**Note:** The last output folder has the highest date and time among the folders in the `outputs/` directory.

# User inputs

The only thing the user needs to provide are the NTuples.


# Configuration

The `n2huff` package uses a combination of two approaches to the configuration:

 - The [Hydra](https://hydra.cc/) library for configuration management.

 - User-defined python modules.

# Hydra configuration

The Hydra configuration file is in YAML format.
The default configuration file is `config/config.yaml`.
You can create your own configuration file in the `config/` directory and pass it to the `n2h.py` script using the `--config-name` option.
If you name your configuration file `config_user.yaml`, you can run the script like this:
```bash
python n2h.py --config-name config_user
```
**Note:** The `.yaml` extension is not needed in the command line.

**Note:** the script looks for configuration files in the `config/` directory.

**Note:** You can take the `config/config_test.yaml` file as a starting point, and modify it according to your needs.

## Configuration priority order

The default configuration is defined in the `n2huff.configuration` module and `config/config.yaml`.
The YAML file `config/config.yaml` has higher priority than the default values defined in the `n2huff.configuration` module.
The configuration can also be modified by the user in their own configuration file and/or in the command line.
The following priority order is applied (from highest to lowest):

1. Command line options (highest priority),

2. User configuration file (e.g. `config_user.yaml`) inheriting from the default configuration file `config/config.yaml`,

3. Default configuration file (`config/config.yaml`),

4. Default values defined in the `n2huff.configuration` module (lowest priority).

## Writting your own configuration file

Some parameters set in `config/config.yaml` can stay unchanged, but others need to be modified by the user.
If the user creates their own configuration file, they can inherit from the default configuration file `config/config.yaml`.
At the top of their configuration file, the user fetches the content of `config/config.yaml` and that's it:
```yaml
defaults:
  - config
  - _self_
```
`_self_` specifies that the user can overwrite some of the parameters in their configuration file.
To overwrite e.g. the parameter `general.name`, add the following code to your configuration file:
```yaml
general:
  name: "new_name"
```
Each parameter can also be overwritten in the command line, e.g.:
```bash
python n2h.py --config-name config_user general.name=another_name
```

## Configuration structure

The configuration is divided into several sections, each with its own parameters:

- `general`: General parameters related to the job. Most importantly, the directory where the output histograms will be saved, and the maximum size of the input NTuples chunk, are defined here.

- `analysis`: Names of modules and functions with the user-defined event selection and weighting.

- `datasets`: Name of the user-defined module containing the input dataset names and functions to treat them is defined here in particular.

- `histo`: Names of the user-defined module and function to create and fill the histograms.

- `disc_var`: Parameters related to the discriminating variable spectra. In particular, the variable's TBranch name.

- `submit`: Parameters related to the submission of the fit job to either a batch system or locally.

- `log`: Parameters related to the logging of the job.

The `hydra` configuration implemented in `n2huff` uses `dataclasses` to define this structure.
Each section has a corresponding `dataclass` defined in the `n2huff/configuration.py` file.
You will find the details of each `dataclass` and its parameters in the docstrings of the `n2huff/configuration.py` file.
Each parameter defined in `n2huff/configuration.py` can be overwritten in the YAML configuration file or in the command line, as described above.
The default values of the parameters set in `n2huff/configuration.py` have the lowest priority.

## Main parameters

This section describes the main parameters that you will likely need to change in your configuration file.

- `general.run_dir`: Directory where the output histograms will be saved. If set to an empty string, a timestamped folder created in the `outputs/` directory will be used. Each job creates one subfolder in the `run_dir`. When `n2h.py` is rerun, it first checks which subfolders contain the output histograms, and skips those jobs.

- `general.max_size`: Maximum size (in bytes) of the input file chunk to be processed by each job. If the total size of the input file exceeds this value, multiple jobs will be created. Note that `n2huff` can only process single files or chunks of files and there is no option to run a job on several files.

- `analysis.selection_module`: Name of the user-defined module containing the event selection function.

- `analysis.selection_function`: Name of the user-defined function, defined in the `analysis.selection_module`, to select events from the input NTuples.

- `analysis.weight_module`: Name of the user-defined module containing the event weighting function.

- `analysis.weight_function`: Name of the user-defined function, defined in the `analysis.weight_module`, to weight events from the input NTuples.

- `analysis.xs_weight_function`: Name of the user-defined function, defined in the `analysis.weight_module`, to compute cross-section weights for events from the input NTuples. The user might provide an empty string to skip the (xTauFramework specific) event-level cross-section weighting.

- `histo.module`: Name of the user-defined module containing the histogram creation and filling function.

- `histo.fill_function`: Name of the user-defined function, defined in the `histo.module`, to create and fill the histograms.

- `datasets.module`: Name of the user-defined module containing the input dataset names and functions to treat them.

- `datasets.nominal_ttree`: Name of the nominal TTree in the input NTuples.

- `datasets.xs_weight_function`: Name of the user-defined function, defined in the `datasets.module`, to get the cross-section for each dataset. This function is called when merging the histograms after all jobs have finished. The user might provide an empty string to skip this function (in situations when the cross-section weight was applied at the per-event level).

- `submit.scheduler`: Scheduler to use for job submission. Options are `local`, `slurm`, and `htcondor`.

# User-defined python modules

The user needs to provide several python modules with functions to select and weight events, create and fill histograms, and provide the input datasets.
These operations are too specific to be implemented in a general way in the `n2huff` package, so the user needs to implement them in their own modules.
It is advisable to create the modules in the `custom` package.
The modules can have any name, but the names need to be specified in the Hydra-based configuration.

## Event selection module

The event selection module needs to contain a function to select events from the input NTuples.
The function needs to have the following parameters in this order:

  - `ttree`: reference to the TTree object from the input NTuple.

  - `akarr`: Awkward Array object created from the TTree.

  - `entry_start`: index of the first event to read from the TTree.

  - `entry_stop`: index of the first event not to be read from the TTree. The inclusive interval of the events to be read is `[entry_start, entry_stop - 1]`.

  - `sample`: string indicating the type of the input data. It can be `Data`, `RealTau` etc.

  - `logger`: logger object to log messages.

The function output is a boolean mask (an Awkward Array) with the same length as the number of events in the TTree chunk, indicating which events pass the selection.

## Weighting module

The weighting module needs to contain a function to weight events from the input NTuples.
The function has the same parameters as the event selection function described above.
The output of the function is an Awkward Array with the same length as the number of events in the TTree chunk, containing the weight for each event.

## Histogram module

The histogram module needs to contain a function to create and fill the histograms.
The function needs to have the following parameters in this order:

  - `ttree` and `akarr`: same as above,

  - `mask`: boolean mask returned by the event selection function,

  - `weight`: event weights returned by the weighting function,

  - `entry_start`, `entry_stop`, `sample`, and `logger`: same as above,

  - `histo_cfg`, `disc_var_cfg`: configuration dictionaries for the histograms and discriminant variables, respectively. These dictionaries are created from the `histo` and `disc_var` sections of the Hydra configuration.

The output of the function is a dictionary with the histogram names as keys and the `hist.Hist` histogram objects as values.

## Datasets module

The datasets module needs to contain the following:

 - A string variable `main_dir` with the main directory where the input datasets are stored.

 - Dictionary `samples` with a list of dataset names for each sample.

   - E.g. the list of data datasets is a value corresponding to the key `Data` in the `samples` dictionary. It is a list of strings, containing the paths of the individual datasets. The paths are relative to `main_dir`.

   - Similarly, the list of MC datasets for the real tau subtraction is a value corresponding to the key `RealTau` in the `samples` dictionary.

 - Function `get_files(main_dir: str, ds_list: List[str]) -> dict[str, List[str]]` that takes as input the main directory and a list of dataset names (it will be called with `data` and `mc` as arguments), and returns a dictionary with the dataset names as keys and the list of files for each dataset as values.

 - Function `get_sum_of_weights_before_skimming(file: str) -> float` that takes as input the path of a single input NTuple file and returns the sum of weights before skimming for that file. This function is called when merging the histograms after all jobs have finished.

# NTuples to use

NTuples for the preparation of the histograms are stored in the `eos` directory `/eos/atlas/atlascerngroupdisk/perf-tau/FakeTau/uff_ntuples_20260131`.
There is about 600 GB there.
NTuples for all the regions, and periods are stored there.
The complete list of the datasets is in the file `src/custom/datasets_list_20260121.txt`.
The file is also stored in the `eos` directory mentioned above.
One needs to filter the list to prepare a list of datasets corresponding to the region, and period of interest.
The script `scripts/make_datasets_modules.py` can be used for this purpose.
See the options and the documentation in the script for more details.
The naming structure of the datasets is described below.

## Regions

In each dataset name, the region is indicated by the substring `gtaXXX`, where `XXX` is a unique number for each region:

| Region | gta code |
|---|---|
| Zmumu | gta233 |
| Gamma | gta235 |
| Wmunu | gta236 |
| ttbar | gta237 |
| MJ | gta238 |

## Periods

Data: the year is indicated by the substring `dataX_YTeV`, where `X` is the year and `Y` is the center-of-mass energy (e.g. `data2015_13TeV`, `data2022_13p6TeV`).

MC: the script `scripts/make_datasets_modules.py` uses the rtag information to filter the MC datasets for each data taking year.

| Period | Data identifier | r-tag | Luminosity (pb⁻¹) |
|---|---|---|---|
| 2015+2016 | data15_13TeV, data16_13TeV | r13167, r14859 | 36646.74 |
| 2017 | data17_13TeV | r13144, r14860 | 44630.6 |
| 2018 | data18_13TeV | r13145, r14861 | 58791.6 |
| 2022 | data22_13p6TeV | r14622, r15540 | 26328.8 |
| 2023 | data23_13p6TeV | r14799, r15224, r15530 | 25204.3 |
| 2024 | data24_13p6TeV | r16083 | 109400.0 |
