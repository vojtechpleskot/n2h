"""
configuration.py
================

This module defines dataclasses for the `hydra` package based structured
configuration management.
Type safety and schema validation is thus enforced.

Classes
-------
Config
    A dataclass representing the expected configuration schema.
"""

from dataclasses import dataclass, field
from typing import Optional, Any, Dict, List

@dataclass
class GeneralConfig:
    """
    General configuration for the qgpy package.

    Attributes
    ----------
    name : str
        The name of the experiment.
    region : str
        The name of the phase space region.
    run_dir : str
        The directory where the jobs will create their output directories and run.
        If not specified, the hydra output directory will be used.
        If specified, each job directory will be copied to the hydra output directory at the end of the run.
    erase_existing : bool
        Whether to erase the existing output directory before running the job.
    copy_output_on_exit : bool
        Whether to copy the job directory to the hydra output directory at the end of the run.
    selection_function : Optional[str]
        The name of the selection function to be used for event selection.
    weight_function : Optional[str]
        The name of the weight function to be used for event weighting.
    xs_weight_function : Optional[str]
        The name of the cross-section weight function to be used for event weighting.
    """

    name                   : str           = field(default = "n2h")
    region                 : str           = field(default = "sr")
    run_dir                : str           = field(default = "")
    erase_existing         : bool          = field(default = False)
    copy_output_on_exit    : bool          = field(default = False)
    max_size               : str           = field(default = "1G")
    do_pileup_syst         : bool          = field(default = False)

@dataclass
class AnalysisConfig:
    """
    A dataclass representing the analysis configuration.

    Attributes
    ----------
    selection_module : str
        The module where the selection function is defined.
    selection_function : str
        The name of the selection function to be used for event selection.
        The function must be defined in the selection_module.
    weight_module : str
        The module where the weight function is defined.
    weight_function : str
        The name of the weight function to be used for event weighting.
        The function must be defined in the weight_module.
    xs_weight_function : str
        The name of the cross-section weight function to be used for event weighting.
        The function must be defined in the weight_module.
        Set it to an empty string if the cross-section weight is to be applied after the histogram merging!
    """
    selection_module       : str   = field(default = "")
    selection_function     : str   = field(default = "")
    weight_module          : str   = field(default = "")
    weight_function        : str   = field(default = "")
    xs_weight_function     : str   = field(default = "")


@dataclass
class DiscVarConfig:
    """
    A dataclass representing the schema for the discriminating variable used in the template fit.

    The discriminating variable is used to bin the input histograms in the template fit.
    It is expected to be a continuous variable with a lower and upper edge.

    Attributes
    ----------
    name: str
        The name of the discriminating variable in the input NTuples.
    label: str
        The label to be used for the discriminating variable in the plots.
    low_edge: float
        The lower edge of the discriminating variable.
    high_edge: float
        The upper edge of the discriminating variable.
    nbins_original: int
        The number of bins of the discriminating variable in the original histograms.
    """

    name     : str   = field(default = "tau_seed_qg_score")
    label    : str   = field(default = "q/g score")
    low_edge : float = field(default = 0.0)
    high_edge: float = field(default = 1.0)
    nbins    : int   = field(default = 100)

@dataclass
class HistoConfig:
    """
    A dataclass representing the schema for the histograms configuration.

    Attributes
    ----------
    module: str
        The module where the histograms and their filling are defined.
        Default is `custom.histograms`.
        The module must contain:
          - At least one function with parameters: ttree, akarr, mask, weight.
            The function returns a `Dict[str, hist.Hist]`.
            It creates all histograms and fills them using the provided TTree, awkward array,
            selection mask, and event weights.
            The function name must be specified in the `fill_function` attribute.
    fill_function: str
        The name of the function in the module that creates and fills the histograms.
    trigger: str
        The tag&probe trigger to be used when making histograms for the trigger-matched fakes.
    binning_pt: str
        String representing the pt binning.
        - `fine`: described in README.md in https://gitlab.cern.ch/atlas-perf-tau/faketau/ufftools/-/tree/408071b067931d0ea0331cce86d13117174ad175
        - `coarse`: described in README.md in https://gitlab.cern.ch/atlas-perf-tau/faketau/ufftools/-/tree/408071b067931d0ea0331cce86d13117174ad175
        - `test`: only one pt bin for quick testing of the code
    """

    module             : str       = field(default = "")
    fill_function      : str       = field(default = "")
    trigger            : str       = field(default = "")
    binning_pt         : str       = field(default = "fine")
    id_working_points  : List[str] = field(default_factory = lambda: ["Loose", "Medium", "Tight"])

@dataclass
class DatasetsConfig:
    """
    A dataclass representing the schema for the datasets configuration.

    Attributes
    ----------
    module: str
        The module where the dataset lists are defined.
        Default is `custom.datasets`.
        The module must contain:
          - String `main_dir` representing the main directory where the datasets are stored.
          - List `data` containing dataset (folder) names.
          - List `mc` containing dataset (folder) names.
          - Function `get_files(main_dir: str, ds_list: List[str]) -> Dict[str, List[str]]`
            that takes the main directory and a list of dataset folder names,
            and returns a dictionary mapping each dataset folder name to a list of file paths.
          - Function `get_sum_of_weights_before_skimming(file: str) -> float`
            that returns the sum of weights before skimming for a given ROOT file.
    nominal_ttree: str
        The name of the nominal TTree in the ROOT files.
    xs_weight_function: str
        The name of the cross-section weight function to be used for MC datasets.
        The function must be defined in the module specified by `module`.
        Set it to an empty string if the cross-section weight is to be applied per event in each job!
    """

    module             : str       = field(default = "custom.datasets")
    nominal_ttree      : str       = field(default = "NOMINAL")
    xs_weight_function : str       = field(default = "")

@dataclass
class SchedulerConfig:
    """
    Base class for the job scheduler configuration.
    This class is not meant to be instantiated directly.
    It serves as a base class for the specific scheduler configurations.
    """
    pass

@dataclass
class LocalSchedulerConfig(SchedulerConfig):
    """
    Configuration of the job submission for the local machine.

    Attributes
    ----------
    max_jobs : int
        The maximum number of jobs to be submitted in parallel.
        E.g. it can be set to the number of CPU cores available on the machine.
        If set to 1, then the jobs are submitted sequentially.
        If set to -1, then all jobs are submitted at once.
    """

    max_jobs   : int            = field(default = 1)

@dataclass
class SlurmSchedulerConfig(SchedulerConfig):
    """
    Configuration of the job submission for the Slurm cluster.

    Attributes
    ----------
    command : str
        The command to be used for submitting the jobs on a cluster.
        If you are missing some options, you can add them to the command.
        E.g. you can set `command` to `sbatch --nice=10` to run the jobs with lower priority.
    partition : str
        The partition to be used for the jobs on a cluster.
    ntasks : int
        The number of tasks to be used for the jobs on a cluster.
    cpus_per_task : int
        The number of CPUs to be used for each task.
    mem : str
        The memory to be used for each task.
    time : str
        The time limit for each task.
    """

    command       : str        = field(default = "sbatch")
    partition     : str        = field(default = "ucjf")
    ntasks        : int        = field(default = 1)
    cpus_per_task : int        = field(default = 1)
    mem           : str        = field(default = "2G")
    time          : str        = field(default = "01:00:00") # 1 hour
    n_running_jobs: int        = field(default = 10) # maximum number of running jobs at the same time


@dataclass
class HTCondorSchedulerConfig(SchedulerConfig):
    """
    Configuration of the job scheduler.

    Attributes
    ----------
    universe: str
        The HTCondor universe type to be used for the jobs.
    should_transfer_files: str
        Whether to transfer files to the worker node.
    when_to_transfer_output: str
        When to transfer the output files.
    request_cpus: int
        The number of CPUs requested for the job.
    request_memory: str
        The memory requested for the job, e.g. "2G", "4G", etc.
    job_flavour: str
        The job flavour to be used for the HTCondor jobs.
        It is used to specify the time limit and resources for the jobs.
        The default is "espresso", which is 20 minutes.
        Other options are "microcentury" (1 hour), "longlunch" (2 hours), etc.
    """

    universe                : str            = field(default = "vanilla")
    should_transfer_files   : str            = field(default = "YES")
    when_to_transfer_output : str            = field(default = "ON_EXIT")
    request_cpus            : int            = field(default = 1)
    request_memory          : str            = field(default = "2G")
    job_flavour             : str            = field(default = "espresso")

@dataclass
class SubmitConfig:
    """
    Configuration of the job submission.

    Attributes
    ----------
    scheduler : str
        The scheduler to be used for submitting the jobs.
        Currently, only "local_parallel" is supported, which runs the jobs in parallel on the local machine.
        Another option for local execution is "local_serial", which runs the jobs sequentially.
        Supported cluster scheduler is just "slurm" at the moment.
    local : LocalSchedulerConfig
        Configuration of the job submission for the local machine.
    slurm : SlurmSchedulerConfig
        Configuration of the job submission for the Slurm cluster.
    htcondor : HTCondorSchedulerConfig
        Configuration of the job submission for the HTCondor cluster.
    """

    scheduler  : str                     = field(default = "local")
    local      : LocalSchedulerConfig    = field(default_factory = LocalSchedulerConfig)
    slurm      : SlurmSchedulerConfig    = field(default_factory = SlurmSchedulerConfig)
    htcondor   : HTCondorSchedulerConfig = field(default_factory = HTCondorSchedulerConfig)

@dataclass
class LogConfig:
    """
    Configuration of the logging.

    Attributes
    ----------
    level : str
        The logging level for the logger.
    """

    level : str = field(default = "INFO")

@dataclass
class PlotConfig:
    """
    Configuration of the plotting.

    Attributes
    ----------
    module : str
        The plotting module to be used.
    plot_function : str
        The plotting function to be used.
        It must correspond to a function name defined in the module.
    """

    module        : str = field(default = "")
    plot_function : str = field(default = "")

@dataclass
class Config:
    """
    A dataclass representing the expected configuration schema.
    """

    general                : GeneralConfig  = field(default_factory = GeneralConfig)
    analysis               : AnalysisConfig = field(default_factory = AnalysisConfig)
    histo                  : HistoConfig    = field(default_factory = HistoConfig)
    disc_var               : DiscVarConfig  = field(default_factory = DiscVarConfig)
    datasets               : DatasetsConfig = field(default_factory = DatasetsConfig)
    submit                 : SubmitConfig   = field(default_factory = SubmitConfig)
    log                    : LogConfig      = field(default_factory = LogConfig)
    plot                   : PlotConfig     = field(default_factory = PlotConfig)
