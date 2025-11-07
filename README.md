# n2huff

This tool reads NTuples and creates histograms needed as input for the `ufftools` package.
The meaning of the name `n2huff` is "NTuples to Histograms UFF".
The tool should be implemented and working by the end of 2025, but delays are possible...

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
/usr/bin/python3.12 -m venv venv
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
cd "/eos/user/${USER:0:1}/${USER}/uff/ufftools" # or whatever path you used for the n2huff package
python n2huff.py --config-name config_test
```
**Note:** You might take config_test.yaml as a starting point for your own configuration file, see [Configuration](#configuration).


## In the future shell sessions

Just activate the virtual environment:
```bash
cd "/eos/user/${USER:0:1}/${USER}/uff/n2huff" # or whatever path you used for the n2huff package
source venv/bin/activate
```

# User inputs

The only thing the user needs to provide are the NTuples.


# Configuration

The `n2huff` package uses the [Hydra](https://hydra.cc/) library for configuration management.
The configuration file is in YAML format.
The default configuration file is `config/config.yaml`.
You should create your own configuration file in the `config/` directory and pass it to the `n2huff.py` script using the `--config-name` option.
If you name your configuration file `config_user.yaml`, you can run the script like this:
```bash
python n2huff.py --config-name config_user
```
**Note:** The `.yaml` extension is not needed in the command line.

**Note:** the script looks for configuration files in the `config/` directory.

**Note:** You can take the `config/config_test.yaml` file as a starting point, and modify it according to your needs.

## Changes to the default configuration

Most parameters set in `config/config.yaml` can stay unchanged.
At the top of their configuration file, the user fetches the content of `config/config.yaml`:
```yaml
defaults:
  - config
  - _self_
```
`_self_` specifies that the user can overwrite some of the parameters in their configuration file.
To overwrite e.g. the parameter `test_file_name`, add the following code to your configuration file:
```yaml
test_file_name: "my_ntuple_name.root"
```
Each parameter can also be overwritten in the command line, e.g.:
```bash
python n2huff.py --config-name config_user test_file_name=another_name.root
```
The priority of the configuration is as follows:
1. Command line options (highest priority),
2. User configuration file (e.g. `config_user.yaml`),
3. Default configuration file (`config/config.yaml`).

## Configuration structure

The configuration is divided into several sections, each with its own parameters:

- `disc_var`: Parameters related to the discriminating variable spectra. In particular, the variable's binning.
- `submit`: Parameters related to the submission of the fit job to either a batch system or locally.

The `hydra` configuration implemented in `n2huff` uses `dataclasses` to define this structure.
Each section has a corresponding `dataclass` defined in the `n2huff/configuration.py` file.
You will find the details of each `dataclass` and its parameters in the docstrings of the `n2huff/configuration.py` file.
Each parameter defined in `n2huff/configuration.py` can be overwritten in the YAML configuration file or in the command line, as described above.
The default values of the parameters set in `n2huff/configuration.py` have the lowest priority.

## Main parameters

This section describes the main parameters that you will likely need to change in your configuration file.
