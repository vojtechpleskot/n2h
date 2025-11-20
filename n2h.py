"""
The main script of the n2huff package.

Usage
-----
To use this module, ensure Hydra is installed:
    
    pip install hydra-core
    
Run a script using Hydra with CLI overrides:

    python n2h.py config.param=value

Note that you can profit from the tab completion feature of Hydra.
To enable it, run the command suggested in the output of the following command:

$ python n2h.py --hydra-help

Examples
--------
Change the config directory path and the config file name:

$ python n2h.py --config-name=config_user --config-path=config

Change the hydra output directory:

$ python n2h.py hydra.run.dir=outputs/2025-11-07/15-16-56
"""

import hydra
from hydra.core.config_store import ConfigStore
from omegaconf import OmegaConf
from n2huff.configuration import Config
import n2huff.submit
import logging
import importlib
import os
import n2huff.utils
import shutil
import pickle
from collections import defaultdict

# Function needed to pickle defaultdict merged_histograms.
def create_dd_of_dict():
    return defaultdict(dict)

# The singleton instance of the ConfigStore is necessary
# for the structured configuration management.
cs = ConfigStore.instance()
cs.store(name = "base_config", node = Config)

@hydra.main(version_base = None, config_path = "config", config_name = "config")
def main(cfg) -> None:
    """
    The main function of the script.

    Parameters
    ----------
    cfg : DictConfig
        The configuration object created by Hydra.
    """

    # Get the logger.
    logger = logging.getLogger("n2huff")
    # logger.setLevel(cfg.log.n2huff)
    # logger.propagate = False
    logger.info("-----------------------------------------------------------")
    logger.info("Running n2huff...")

    # Print the configuration.
    logger.info(OmegaConf.to_yaml(cfg))

    # Convert DictConfig to an object where nested attributes
    # become instances of your dataclasses.
    cfg = OmegaConf.to_object(cfg)

    # Get the output directory from the Hydra runtime configuration.
    output_dir = hydra.core.hydra_config.HydraConfig.get().runtime.output_dir


    # run_dir is a directory to which each job will write its outputs when running.
    # Each job will create a subdirectory in the run_dir with its own name.
    # If cfg.general.run_dir is an empty string, set run_dir to the output_dir.
    # If it is not empty, set run_dir to the value of cfg.general.run_dir.
    # In this case, it will be copied to the output_dir at the end of the run.
    if cfg.general.run_dir:
        run_dir = cfg.general.run_dir
    else:
        run_dir = output_dir

    # Import the datasets module specified in the configuration.
    ds = importlib.import_module(cfg.datasets.module)

    # Note: input_files is a dictionary of the form:
    # {
    #     'data': {
    #         'dataset1': [file1, file2, ...],
    #         'dataset2': [file1, file2, ...],
    #         ...
    #     },
    #     'mc': {
    #         'dataset1': [file1, file2, ...],
    #         'dataset2': [file1, file2, ...],
    #         ...
    #     }
    # }
    input_files = {
        'data': ds.get_files(ds.main_dir, ds.data),
        'mc': ds.get_files(ds.main_dir, ds.mc),
    }

    # For each job, prepare the job dictionary and store it in a list.
    jobs = []

    # output_files has a similar structure as input_files, but has one more level:
    # {
    #     'data': {
    #         'dataset1': {
    #             'file1': [],
    #             'file2': [],
    #             ...
    #         },
    #         ...
    #     },
    #     ...
    # }
    # The reason for this complicated structure is the proper handling of
    # sum of weights before skimming for each input file and dataset.
    output_files = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))

    for i, data_type in enumerate(sorted(input_files.keys())):
        for j, dataset in enumerate(sorted(input_files[data_type].keys())):

            logger.info(f"Preparing jobs for dataset {dataset} ({data_type}, {len(input_files[data_type][dataset])} files)...")
            for k, file in enumerate(sorted(input_files[data_type][dataset])):

                # Check the file size.
                file_size = os.path.getsize(file)
                n_parts = 1 + file_size // n2huff.utils.str2size(cfg.general.max_size)

                for part in range(n_parts):

                    job_name = f"n2h{i}_{j}_{k}_{part}"
                    job = {
                        'job_name': job_name,
                        'job_dir': f"{run_dir}/{data_type}_{dataset.replace('/', '_')}_{file.split('/')[-1]}_part{part}",
                        'target_dir': output_dir,
                        'is_data': data_type == 'data',
                        'copy_output_on_exit': cfg.general.copy_output_on_exit,
                        'main_dir': ds.main_dir,
                        'dataset': dataset,
                        'file': file,
                        'part': part,
                        'n_parts': n_parts,
                        'ttree_name': cfg.datasets.nominal_ttree,
                        'analysis_cfg': cfg.analysis,
                        'disc_var_cfg': cfg.disc_var,
                    }

                    # Erase the job directory if it already exists and the deletion is requested.
                    if cfg.general.erase_existing and os.path.exists(job['job_dir']):
                        shutil.rmtree(job['job_dir'])

                    # Create the job_dir directory.
                    os.makedirs(job['job_dir'], exist_ok = True)

                    # Skip the job if the output file already exists in the job directory.
                    output_file = f"{job['job_dir']}/histograms.pkl"
                    if os.path.exists(output_file):
                        logger.info(f"Output file {output_file} already exists. Skipping job {job_name}.")
                        output_files[data_type][dataset][file].append(output_file)
                    else:
                        logger.info(f"Prepared job {job_name} for submission.")
                        jobs.append(job)

    # Submit the jobs.
    if jobs:
        logger.info(f"Prepared {len(jobs)} jobs for submission. Submitting them now...")
        # The submission function must have the same name as the scheduler specified in the configuration.
        f = getattr(n2huff.submit, cfg.submit.scheduler)
        f(cfg = getattr(cfg.submit, cfg.submit.scheduler), jobs = jobs)





    # Merge histograms from all jobs.
    # Keep the merged histograms in a dictionary of the form:
    # {
    #     'data': {
    #         'dataset1': {
    #             'histogram1': histo,
    #             'histogram2': histo,
    #             ...
    #         },
    #         ...
    #     },
    #     ...
    # }
    merged_histograms = defaultdict(create_dd_of_dict)

    # Import the get_sum_of_weights_before_skimming function from the datasets module.
    get_sum_of_weights_before_skimming = getattr(ds, 'get_sum_of_weights_before_skimming', None)
    if get_sum_of_weights_before_skimming is None:
        logger.warning("The function get_sum_of_weights_before_skimming is not defined in the datasets module.")
    
    # Do the merging separately for data and mc...
    for data_type in output_files:

        # ...and for each dataset...
        for dataset in output_files[data_type]:

            # The sum of weights before skimming for the dataset.
            sum_of_weights_before_skimming = 0.

            # ...and for each input file...
            for input_file in output_files[data_type][dataset]:

                # Retrieve the sum of weights before skimming for the input file.
                sum_of_weights_before_skimming += get_sum_of_weights_before_skimming(input_file)

                # ...and for each output histogram file corresponding to the input file.
                for output_file in output_files[data_type][dataset][input_file]:

                    # Open the histograms pickle file.
                    with open(output_file, "rb") as f:
                        d = pickle.load(f)

                        # Merge the histograms.
                        if not merged_histograms[data_type][dataset]:
                            merged_histograms[data_type][dataset] = d
                        else:
                            for name, histo in d.items():
                                merged_histograms[data_type][dataset][name] += histo

            # Normalize the merged histograms corresponding to the dataset by the sum of weights before skimming.
            # Multiply it by the XS * k-factor * filter efficiency if requested.
            if data_type != 'data':
                for name, histo in merged_histograms[data_type][dataset].items():
                    xs_weight_function = getattr(ds, cfg.datasets.xs_weight_function, None)
                    if xs_weight_function is not None:
                        histo *= xs_weight_function(dataset) / sum_of_weights_before_skimming
                    else:
                        histo *= 1.0 / sum_of_weights_before_skimming

                    # Also scale by the luminosity.
                    histo *= cfg.general.lumi
        
    # Save the merged histograms to the output directory.
    output_file = f"{output_dir}/merged_histograms.pkl"
    with open(output_file, "wb") as f:
        pickle.dump(merged_histograms, f)









    

    # Print a message about the successful run.
    logger.info("n2huff run successfully.")
    logger.info("-----------------------------------------------------------")

# Call the main function.
if __name__ == "__main__":
    main()
