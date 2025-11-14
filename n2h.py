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
import custom.selection
import custom.weights
import logging
import uproot
import vector
import awkward as ak
import time
import hist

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
    cfg_n2h = OmegaConf.to_object(cfg)

    # Get the output directory from the Hydra runtime configuration.
    output_dir = hydra.core.hydra_config.HydraConfig.get().runtime.output_dir

    # To ease conversion to vector objects
    vector.register_awkward()





    with uproot.open(cfg_n2h.test_file_name) as f:
        # print the keys of the file
        logger.info(f"Keys in the file {cfg_n2h.test_file_name}: {f.keys()}")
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

        print("sum of weights before skimming:", h_metadata.values()[7])
        # Variable to be read from the ttree
        variables = [cfg_n2h.disc_var.name]

        # set timer here
        start_time = time.time()
        akarr = ttree.arrays(variables, library = 'ak')
        end_time = time.time()
        print(f"Time taken to read arrays: {end_time - start_time} seconds")

        # Retrieve and call the selection function from custom.selection module
        mask = getattr(custom.selection, cfg_n2h.selection_function)(ttree, akarr)

        # Retrieve and call the weight function from custom.weights module
        weight = getattr(custom.weights, cfg_n2h.weight_function)(ttree, akarr)

        # Retrieve and call the xs_weight function from custom.weights module
        xs_weight = getattr(custom.weights, cfg_n2h.xs_weight_function)(ttree, akarr)
        xs_weight = xs_weight / h_metadata.values()[7] * cfg_n2h.lumi  # normalize by sum of weights
        print(xs_weight)

        # Calculate total weight
        total_weight = weight * xs_weight

        # Apply the selection mask to the total weight and fill a histogram
        selected_weights = total_weight[mask]

        pt = akarr["tau_p4"].pt[mask]

        h = hist.Hist(hist.axis.Regular(12, 0, 120, label="pT [GeV]")).fill(pt, weight=selected_weights)
        print(h)

        print(akarr)
        print(akarr["tau_p4"])
        print("len(akarr):", len(akarr))
        print("len(akarr[mask]):", len(akarr[mask]))
        print("len(akarr[mask]['tau_p4']):", len(akarr[mask]['tau_p4']))
        print("len(akarr['tau_p4'][mask])", len(akarr["tau_p4"][mask]))



    

    # Print a message about the successful run.
    logger.info("n2huff run successfully.")
    logger.info("-----------------------------------------------------------")

# Call the main function.
if __name__ == "__main__":
    main()
