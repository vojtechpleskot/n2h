import n2huff.utils
import n2huff.configuration
import os
import shutil
import uproot
import hist
import importlib
import time
import pickle

def run_job(
        job_name: str,
        job_dir: str,
        target_dir: str,
        copy_output_on_exit: bool,
        is_data: bool,
        main_dir: str,
        dataset: str,
        file: str,
        part: int,
        n_parts: int,
        analysis_cfg: n2huff.configuration.AnalysisConfig,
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
    logger = n2huff.utils.create_logger(job_name, outdir = job_dir)
    logger.info("Beginning of the run_job function...")

    # Import the selection and weight modules.
    selection_module = importlib.import_module(analysis_cfg.selection_module)
    weight_module = importlib.import_module(analysis_cfg.weight_module)






    # Open the input ROOT file using uproot.
    with uproot.open(file) as f:
        # print the keys of the file
        logger.info(f"Keys in the file {file}: {f.keys()}")
        ttree = f["NOMINAL"]
        # print the branches of the ttree
        logger.info(f"Branches in the ttree NOMINAL:")
        for key in sorted(ttree.keys()):
            logger.info(f"    {key}")
        # print the content of the h_metadata histogram
        h_metadata = f["h_metadata"]
        logger.info(f"Content of the h_metadata histogram:")
        for value, label in zip(h_metadata.values(), h_metadata.axis().labels()):
            logger.info(f"    {label}: {value}")

        logger.info("sum of weights before skimming:", h_metadata.values()[7])
        # Variable to be read from the ttree
        variables = [disc_var_cfg.name]

        # set timer here
        start_time = time.time()
        akarr = ttree.arrays(variables, library = 'ak')
        end_time = time.time()
        logger.info(f"Time taken to read arrays: {end_time - start_time} seconds")

        # Retrieve and call the selection function from custom.selection module
        mask = getattr(selection_module, analysis_cfg.selection_function)(ttree, akarr)

        # Retrieve and call the weight function from custom.weights module
        weight = getattr(weight_module, analysis_cfg.weight_function)(ttree, akarr, is_data)

        # Retrieve and call the xs_weight function from custom.weights module
        xs_weight = getattr(weight_module, analysis_cfg.xs_weight_function)(ttree, akarr, is_data)
        if not is_data:
            xs_weight = xs_weight / h_metadata.values()[7] * analysis_cfg.lumi  # normalize by sum of weights
        logger.info(xs_weight)

        # Calculate total weight
        total_weight = weight * xs_weight

        # Apply the selection mask to the total weight and fill a histogram
        selected_weights = total_weight[mask]

        pt = akarr["tau_p4"].pt[mask]

        h = hist.Hist(hist.axis.Regular(12, 0, 120, label="pT [GeV]"), storage = hist.storage.Weight()).fill(pt, weight = selected_weights)
        logger.info(h)
        d = {
            "histogram": h,
        }

        with open(os.path.join(job_dir, "histograms.pkl"), "wb") as f:
            pickle.dump(d, f)

        logger.info(akarr)
        logger.info(akarr["tau_p4"])
        logger.info("len(akarr):", len(akarr))
        logger.info("len(akarr[mask]):", len(akarr[mask]))
        logger.info("len(akarr[mask]['tau_p4']):", len(akarr[mask]['tau_p4']))
        logger.info("len(akarr['tau_p4'][mask])", len(akarr["tau_p4"][mask]))







    # At the end of the job, copy the directory job_dir to the target_dir,
    # unless job_dir is subdirectory of target_dir.
    # Note: copy the whole directory, not just the contents.
    if copy_output_on_exit:
        if not os.path.commonpath([os.path.abspath(job_dir), os.path.abspath(target_dir)]) == os.path.abspath(target_dir):
            dest = os.path.join(target_dir, os.path.basename(job_dir))
            shutil.copytree(job_dir, dest, dirs_exist_ok=True)

    # Return.
    return