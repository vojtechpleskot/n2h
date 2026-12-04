import n2huff.utils
import n2huff.configuration
import os
import shutil
import uproot
import importlib
import time
import pickle
from memory_profiler import profile

# @profile
def run_job(
        job_name: str,
        job_dir: str,
        target_dir: str,
        copy_output_on_exit: bool,
        sample: str,
        file: str,
        part: int,
        n_parts: int,
        ttree_name: str,
        log_level: str,
        analysis_cfg: n2huff.configuration.AnalysisConfig,
        histo_cfg: n2huff.configuration.HistoConfig,
        disc_var_cfg: n2huff.configuration.DiscVarConfig,
        ) -> None:
    """
    Run the job with the given configuration.

    Parameters
    ----------
    job : Dict[str, Any]
        The job configuration dictionary containing all necessary settings for the job.

    Returns
    -------
    ret : None
        The output of the job is saved to the output directory defined in the job configuration.
    """

    # Uncomment the following lines if you want to use matplotlib for plotting in this function!
    # # Avoid X server issues in non-GUI environments.
    # matplotlib.use('Agg')

    # Create the job logger.
    logger = n2huff.utils.create_logger(job_name, outdir = job_dir, level = log_level)
    logger.info("Beginning of the run_job function")

    # Determine the interval of events to be processed in this part.
    entry_start, entry_stop = None, None
    if n_parts > 1:
        logger.info(f"Calculating event range for part {part} / {n_parts}")
        with uproot.open(file) as f:
            ttree = f[ttree_name]
            n_events = ttree.num_entries
        events_per_part = n_events // n_parts
        entry_start = part * events_per_part
        if part < n_parts - 1:
            entry_stop = (part + 1) * events_per_part
        logger.info(f"Processing events from {entry_start} to {entry_stop}")
    
    # Import the selection and weight modules.
    logger.info("Importing selection and weight modules")
    selection_module = importlib.import_module(analysis_cfg.selection_module)
    weight_module = importlib.import_module(analysis_cfg.weight_module)

    # Open the input ROOT file using uproot.
    logger.info(f"Opening input file: {file}")
    with uproot.open(file) as f:

        # print the keys of the file
        logger.info(f"Keys in the file {file}: {f.keys()}")
        ttree = f[ttree_name]

        # # print the branches of the ttree
        # logger.info(f"Branches in the ttree {ttree_name}:")
        # for key in sorted(ttree.keys()):
        #     logger.info(f"    {key}")
        
        # Variable to be read from the ttree
        variables = [disc_var_cfg.name]

        # set timer here
        start_time = time.time()
        akarr = ttree.arrays(variables, library = 'ak', entry_start = entry_start, entry_stop = entry_stop)
        end_time = time.time()
        logger.info(f"Time taken to read one TBranch: {end_time - start_time} seconds")

        # Log the number of events read
        n_events_read = len(akarr[variables[0]])
        logger.info(f"Number of events read: {n_events_read}")

        # Skip processing if no events are read
        if n_events_read == 0:

            logger.info("No events read from the file. Skipping processing.")
            histos = {}

        else:

            # Retrieve and call the selection function from custom.selection module
            logger.info("Applying selection function")
            logger.info("cwd: " + os.getcwd())

            mask = getattr(selection_module, analysis_cfg.selection_function)(ttree, akarr, entry_start, entry_stop, sample, logger)

            # Retrieve and call the weight function from custom.weights module
            logger.info("Calculating event weights")
            weight = getattr(weight_module, analysis_cfg.weight_function)(ttree, akarr, entry_start, entry_stop, sample, logger)

            # Retrieve and call the xs_weight function from custom.weights module
            if sample != 'Data':
                xs_weight_function = getattr(weight_module, analysis_cfg.xs_weight_function, None)
                if xs_weight_function:
                    logger.info("Calculating cross-section weights")
                    weight = weight * xs_weight_function(ttree, akarr, entry_start, entry_stop, sample, logger)

            # Load the histogramming module
            logger.info("Filling histograms")
            histo_module = importlib.import_module(histo_cfg.module)
            histos = getattr(histo_module, histo_cfg.fill_function)(ttree, akarr, mask, weight, entry_start, entry_stop, sample, logger, histo_cfg, disc_var_cfg)

        # Save the histograms to a pickle file in the job directory.
        logger.info("Saving histograms to pickle file")
        with open(os.path.join(job_dir, "histograms.pkl"), "wb") as f:
            pickle.dump(histos, f)

    # At the end of the job, copy the directory job_dir to the target_dir,
    # unless job_dir is subdirectory of target_dir.
    # Note: copy the whole directory, not just the contents.
    if copy_output_on_exit:
        if not os.path.commonpath([os.path.abspath(job_dir), os.path.abspath(target_dir)]) == os.path.abspath(target_dir):
            logger.info(f"Copying output from {job_dir} to {target_dir}")
            dest = os.path.join(target_dir, os.path.basename(job_dir))
            shutil.copytree(job_dir, dest, dirs_exist_ok=True)

    # Return.
    return