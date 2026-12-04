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
import n2huff.utils
import importlib
import os
import shutil
import pickle
from collections import defaultdict
import custom.plotting_example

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

    # Create the run_dir directory if it does not exist.
    os.makedirs(run_dir, exist_ok = True)

    # Get the logger.
    logger = n2huff.utils.create_logger(cfg.general.name, outdir = run_dir, level = cfg.log.level)
    logger.info("-----------------------------------------------------------")
    logger.info("Configuration loaded successfully. Here it is:")

    # Print the configuration.
    logger.info(OmegaConf.to_yaml(cfg))

    # Convert DictConfig to an object where nested attributes
    # become instances of your dataclasses.
    cfg = OmegaConf.to_object(cfg)

    # Import the datasets module specified in the configuration.
    ds = importlib.import_module(cfg.datasets.module)

    # Note: input_files is a dictionary of the form:
    # {
    #     'Data': {
    #         'dataset1': [file1, file2, ...],
    #         'dataset2': [file1, file2, ...],
    #         ...
    #     },
    #     'RealTau': {
    #         'dataset1': [file1, file2, ...],
    #         'dataset2': [file1, file2, ...],
    #         ...
    #     }
    # }
    input_files = {
        sample : ds.get_files(ds.main_dir, ds.samples[sample]) for sample in ds.samples
    }


    # ---------------------------------------------------------------
    # Prepare and submit jobs.
    # ---------------------------------------------------------------

    # For each job, prepare the job dictionary and store it in a list.
    jobs = []

    # output_files has a similar structure as input_files, but has one more level:
    # {
    #     'Data': {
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

    for i, sample in enumerate(sorted(input_files.keys())):
        for j, dataset in enumerate(sorted(input_files[sample].keys())):

            logger.info(f"Preparing jobs for dataset {dataset} ({sample}, {len(input_files[sample][dataset])} files)...")
            for k, file in enumerate(sorted(input_files[sample][dataset])):

                # Check the file size.
                file_size = os.path.getsize(file)
                n_parts = 1 + file_size // n2huff.utils.str2size(cfg.general.max_size)

                for part in range(n_parts):

                    job_name = f"n2h{i}_{j}_{k}_{part}"
                    job = {
                        'job_name': job_name,
                        'job_dir': f"{run_dir}/{sample}_{dataset.replace('/', '_')}_{file.split('/')[-1]}_part{part}",
                        'target_dir': output_dir,
                        'sample': sample,
                        'copy_output_on_exit': cfg.general.copy_output_on_exit,
                        'file': file,
                        'part': part,
                        'n_parts': n_parts,
                        'ttree_name': cfg.datasets.nominal_ttree,
                        'log_level': cfg.log.level,
                        'analysis_cfg': cfg.analysis,
                        'histo_cfg': cfg.histo,
                        'disc_var_cfg': cfg.disc_var,
                    }

                    # Erase the job directory if it already exists and the deletion is requested.
                    if cfg.general.erase_existing and os.path.exists(job['job_dir']):
                        shutil.rmtree(job['job_dir'])

                    # Create the job_dir directory.
                    os.makedirs(job['job_dir'], exist_ok = True)

                    # Skip the job if the output file already exists in the job directory.
                    output_file = f"{job['job_dir']}/histograms.pkl"
                    output_file_copied = f"{output_dir}/{os.path.basename(job['job_dir'])}/histograms.pkl"
                    if not cfg.general.copy_output_on_exit and os.path.exists(output_file):
                        logger.debug(f"Output file {output_file} already exists. Skipping job {job_name}.")
                        output_files[sample][dataset][file].append(output_file)
                    elif cfg.general.copy_output_on_exit and os.path.exists(output_file_copied):
                        logger.debug(f"Output file {output_file_copied} already exists. Skipping job {job_name}.")
                        output_files[sample][dataset][file].append(output_file_copied)
                    else:
                        logger.debug(f"Prepared job {job_name} for submission.")
                        jobs.append(job)

    # Submit the jobs.
    if jobs:
        logger.info(f"Prepared {len(jobs)} jobs for submission. Submitting them now...")
        for job in jobs:
            logger.debug(f"Submitting job {job['job_name']}...")
            logger.debug(f"Job directory: {job['job_dir']}")
            logger.debug(f"Output directory: {job['target_dir']}")
            logger.debug(f"Sample: {job['sample']}")
            logger.debug(f"Input file: {job['file']}")
            logger.debug(f"Part: {job['part']} of {job['n_parts']}")
        # The submission function must have the same name as the scheduler specified in the configuration.
        f = getattr(n2huff.submit, cfg.submit.scheduler)
        f(cfg = getattr(cfg.submit, cfg.submit.scheduler), jobs = jobs)


    # ---------------------------------------------------------------
    # Merge histograms corresponding to each dataset.
    # ---------------------------------------------------------------

    # Keep the merged histograms in a dictionary of the form:
    # {
    #     'Data': {
    #         'dataset1': {
    #             'histogram1': histo,
    #             'histogram2': histo,
    #             ...
    #         },
    #         ...
    #     },
    #     ...
    # }

    # Check whether the output file with the merged histograms already exists.
    # If it exists, load it. Otherwise, create an empty defaultdict.
    if cfg.general.copy_output_on_exit:
        merged_histograms_file = f"{output_dir}/merged_histograms.pkl"
    else:
        merged_histograms_file = f"{run_dir}/merged_histograms.pkl"

    if os.path.exists(merged_histograms_file):
        logger.info(f"Merged histograms file {merged_histograms_file} already exists. Skipping merging step.")
        with open(merged_histograms_file, "rb") as f:
            merged_histograms = pickle.load(f)
            logger.info("Merged histograms loaded successfully.")
    else:
        logger.info("Preparing empty defaultdict for merged histograms")
        merged_histograms = defaultdict(create_dd_of_dict)

        # Import the get_sum_of_weights_before_skimming function from the datasets module.
        logger.info(f"Importing get_sum_of_weights_before_skimming function from {cfg.datasets.module} module")
        get_sum_of_weights_before_skimming = getattr(ds, 'get_sum_of_weights_before_skimming', None)
        if get_sum_of_weights_before_skimming is None:
            logger.warning(f"The function get_sum_of_weights_before_skimming is not defined in the {cfg.datasets.module} module.")
        
        logger.info("Looping over all jobs and all histograms")
        # Do the merging separately for data and mc...
        for sample in output_files:
            logger.debug(f"  data type: {sample}")

            # ...and for each dataset...
            for dataset in output_files[sample]:
                logger.debug(f"    dataset: {dataset}")

                # The sum of weights before skimming for the dataset.
                sum_of_weights_before_skimming = 0.

                # ...and for each input file...
                for input_file in output_files[sample][dataset]:
                    logger.debug(f"      input file: {input_file}")

                    # Retrieve the sum of weights before skimming for the input file.
                    sum_of_weights_before_skimming += get_sum_of_weights_before_skimming(input_file)
                    logger.debug(f"        sum of weights before skimming for {input_file}: {get_sum_of_weights_before_skimming(input_file)}")

                    # ...and for each output histogram file corresponding to the input file.
                    for output_file in output_files[sample][dataset][input_file]:
                        logger.debug(f"        output file: {output_file}")

                        # Open the histograms pickle file.
                        logger.debug(f"          Opening histogram file: {output_file}")
                        with open(output_file, "rb") as f:
                            d = pickle.load(f)

                            # # Empty dictionaries are possible when there were no events in the input file.
                            # if not d:
                            #     logger.debug(f"          Histogram dictionary is empty. Skipping.")
                            #     continue

                            # Merge the histograms.
                            logger.debug(f"          Merging histograms from the file")
                            if not merged_histograms[sample][dataset]:
                                merged_histograms[sample][dataset] = d
                            else:
                                for name, histo in d.items():
                                    merged_histograms[sample][dataset][name] += histo

                # Normalize the merged histograms corresponding to the dataset by the sum of weights before skimming.
                # Multiply it by the XS * k-factor * filter efficiency if requested.
                if sample != 'Data':
                    logger.debug(f"    Normalizing merged histograms for dataset {dataset} by sum of weights before skimming and cross-section")
                    logger.debug(f"      Sum of weights before skimming: {sum_of_weights_before_skimming}")
                    for name, histo in merged_histograms[sample][dataset].items():
                        xs_weight_function = getattr(ds, cfg.datasets.xs_weight_function, None)
                        if xs_weight_function is not None:
                            logger.debug(f"    xs weight: {xs_weight_function(dataset)}")
                            histo *= xs_weight_function(dataset) / sum_of_weights_before_skimming
                        else:
                            histo *= 1.0 / sum_of_weights_before_skimming

                        # Also scale by the luminosity.
                        lumi_dict = getattr(ds, 'lumi', None)
                        for rtag in lumi_dict:
                            if rtag in dataset:
                                logger.debug(f"    Scaling dataset {dataset} by luminosity: {lumi_dict[rtag]}")
                                histo *= lumi_dict[rtag]
                                break

        # Save the merged histograms to a pickle file.
        logger.info("Saving merged histograms to file.")
        with open(merged_histograms_file, "wb") as f:
            pickle.dump(merged_histograms, f)
            logger.info("Merged histograms saved successfully.")
    
    # ---------------------------------------------------------------
    # Merge histograms corresponding to each sample.
    # ---------------------------------------------------------------

    # Prepare the output file name for the final histograms.
    if cfg.general.copy_output_on_exit:
        final_histograms_file = f"{output_dir}/final_histograms.pkl"
    else:
        final_histograms_file = f"{run_dir}/final_histograms.pkl"
    
    # Check whether the output file with the merged histograms already exists.
    # If it exists, load it. Otherwise, create an empty defaultdict and perform the merging.
    if os.path.exists(final_histograms_file):
        logger.info(f"Final histograms file {final_histograms_file} already exists. Skipping final merging step.")
    else:
        output_histograms = defaultdict(dict)

        for sample in merged_histograms:
            # Get the histogram names from the first dataset of each sample.
            names = n2huff.utils.find_deepest_keys(merged_histograms[sample])
            logger.debug(f"Histogram names to be merged: {names}")
            logger.info(f"Merging histograms for data type: {sample}")
            for name in names:
                name = name.format(sample)
                logger.info(f"  Merging histogram: {name}")
                for dataset in merged_histograms[sample]:
                    logger.debug(f"    From dataset: {dataset}")
                    if dataset not in input_files[sample]:
                        logger.debug(f"    Dataset {dataset} not found in input files for data type {sample}. Skipping.")
                        continue
                    if not merged_histograms[sample][dataset]:
                        logger.debug(f"    merged_histograms[{sample}][{dataset}] is empty. Skipping.")
                        continue
                    if name not in output_histograms[sample]:
                        output_histograms[sample][name] = merged_histograms[sample][dataset][name]
                    else:
                        output_histograms[sample][name] += merged_histograms[sample][dataset][name]
        # ---------------------------------------------------------------
        


        # For debugging, print the structure of the merged histograms.
        logger.debug(f"  Final histograms:")
        for key in sorted(merged_histograms.keys()):
            logger.debug(f"    {key}:")
            for subkey in sorted(merged_histograms[key].keys()):
                logger.debug(f"      {subkey}:")
                for hist_name in sorted(merged_histograms[key][subkey].keys()):
                    logger.debug(f"        {hist_name}")
                    logger.debug(f"          Values   : {merged_histograms[key][subkey][hist_name].values()}")
                    logger.debug(f"          Variances: {merged_histograms[key][subkey][hist_name].variances()}")

        # Save the merged histograms to a pickle file.
        with open(final_histograms_file, "wb") as f:
            pickle.dump(output_histograms, f)

    
    # ---------------------------------------------------------------
    # Create the nominal ufftools input files.
    # ---------------------------------------------------------------

    # Create a directory to store the ufftools input files.
    if cfg.general.copy_output_on_exit:
        dirname = f"{output_dir}/uff_inputs"
    else:
        dirname = f"{run_dir}/uff_inputs"
    os.makedirs(dirname, exist_ok = True)

    # Load the final histograms.
    with open(final_histograms_file, "rb") as f:
        final_histograms = pickle.load(f)

    # Write all the histograms to a single ufftools input file, first.
    # This is for compatibility with the previous version of the code.
    ufftools_file = f"{dirname}/nominal_{cfg.general.region}.yaml"
    logger.info(f"Creating ufftools input file: {ufftools_file}")
    with open(ufftools_file, 'w') as file:
        for sample, histograms in final_histograms.items():
            for name in sorted(histograms.keys()):
                if sample == "FakeTau":
                    continue
                h = histograms[name]
                file.write(f'{cfg.general.region}_{name}:\n')
                file.write(f'  values: {h.values().tolist()}\n')
                file.write(f'  variances: {h.variances().tolist()}\n')

    # Second, create one ufftools input file for each ID working point specified in the configuration.
    # Loop over the ID working points specified in the configuration and create a ufftools input file for each of them.
    # Store the name, values, and variances for each histogram.
    for wp in cfg.histo.id_working_points:
        ufftools_file = f"{dirname}/nominal_{cfg.general.region}_{wp}.yaml"
        logger.info(f"Creating ufftools input file: {ufftools_file}")
        with open(ufftools_file, 'w') as file:
            for sample, histograms in final_histograms.items():
                if sample == "FakeTau":
                    continue
                for name in sorted(histograms.keys()):
                    if wp in name:
                        h = histograms[name]
                        file.write(f'{cfg.general.region}_{name}:\n')
                        file.write(f'  values: {h.values().tolist()}\n')
                        file.write(f'  variances: {h.variances().tolist()}\n')


    # ---------------------------------------------------------------
    # Create the pileup systematics ufftools input files.
    # ---------------------------------------------------------------

    if cfg.general.do_pileup_syst:
        # Take the Data histograms in final_histograms and copy them;
        # create a new dictionary with the same structure, but with the sample name changed to "ffp" and the histogram names changed to have "ffp" instead of "Data"
        # Then, subtract the RealTau histograms from the new "ffp" histograms, and save the result to a new ufftools input file.

        trig = "Trig" if cfg.histo.trigger else "noTrig"

        # Create a new dictionary with the same structure as final_histograms, but with the sample name changed to "ffp" and the histogram names changed to have "ffp" instead of "Data"
        for wp in cfg.histo.id_working_points:

            ufftools_file = f"{dirname}/syst_{cfg.general.region}_{wp}_{trig}_ffp.yaml"
            logger.info(f"Creating ufftools input file: {ufftools_file}")
            with open(ufftools_file, 'w') as file:

                for name in sorted(final_histograms["Data"].keys()):
                    if wp in name:
                        data = final_histograms["Data"][name]
                        real = final_histograms["RealTau"][name.replace("Data", "RealTau")]
                        real[:] = list(zip(-real.values(), real.variances()))
                        h = data + real
                        new_name = name.replace("Data", "ffp")
                        file.write(f'{cfg.general.region}_{new_name}:\n')
                        file.write(f'  values: {h.values().tolist()}\n')
                        file.write(f'  variances: {h.variances().tolist()}\n')

    # ---------------------------------------------------------------
    # Create the remaining systematics ufftools input files.
    # ---------------------------------------------------------------

    syst_sample = "FakeTau"

    # Get the combinations of ID-Trig-syst from the histogram names.
    if syst_sample in final_histograms:
        syst_combinations = n2huff.utils.find_deepest_keys(final_histograms[syst_sample]) # Start with all histogram names.
        syst_combinations = [name[4:] if name.startswith("anti") else name for name in syst_combinations] # Remove 'anti' from ID.
        syst_combinations = set(["_".join(name.split("_")[:3]) for name in syst_combinations]) # Keep only ID-Trig-syst.

        # Create ufftools input files for each systematic variation.
        for syst_combination in syst_combinations:
            syst_ufftools_file = f"{dirname}/syst_{cfg.general.region}_{syst_combination}.yaml"

            # Get the histogram names corresponding to the systematic combination, both ID and anti-ID.
            h_names = [name for name in final_histograms[syst_sample].keys() if syst_combination in name]
            
            logger.info(f"Creating ufftools systematic input file: {syst_ufftools_file}")
            with open(syst_ufftools_file, 'w') as file:
                for name in sorted(h_names):
                    h = final_histograms[syst_sample][name]
                    file.write(f'{cfg.general.region}_{name}:\n')
                    file.write(f'  values: {h.values().tolist()}\n')
                    file.write(f'  variances: {h.variances().tolist()}\n')

    # # ---------------------------------------------------------------
    # # Create plots.
    # # ---------------------------------------------------------------

    # # Load the plotting module
    # if "Data" in final_histograms and "RealTau" in final_histograms:
    #     logger.info("Plotting nominal histograms")
    #     plot_module = importlib.import_module(cfg.plot.module)
    #     getattr(plot_module, cfg.plot.plot_function)(final_histograms_file, output_dir, logger)

    # Print a message about the successful run.
    logger.info("n2huff run successfully.")
    logger.info("-----------------------------------------------------------")

# Call the main function.
if __name__ == "__main__":
    main()
