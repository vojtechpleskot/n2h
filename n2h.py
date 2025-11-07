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
import logging
import uproot
import vector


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






    with uproot.open(cfg_n2h.test_file_name) as f:
        # print the keys of the file
        logger.info(f"Keys in the file {cfg_n2h.test_file_name}: {f.keys()}")
        tree = f["NOMINAL"]
        # print the branches of the tree
        logger.info(f"Branches in the tree NOMINAL: {tree.keys()}")
        # print the content of the h_metadata histogram
        h_metadata = f["h_metadata"]
        logger.info(f"Content of the h_metadata histogram: {h_metadata.values()}")
        # print the bin labels of the h_metadata histogram
        logger.info(f"Bin labels of the h_metadata histogram: {h_metadata.axis().labels()}")

        # read a testing p4 variable
        data = tree.arrays(variables, library = 'ak')
        print(data[0]['tau_0_p4'])

        arr = []
        for var in variables:
            if 'p4' in var:
                # convert 4-vector components into vector objects
                p4 = vector.zip({'x' : data[var]['fP']['fX'],
                                    'y' : data[var]['fP']['fY'],
                                    'z' : data[var]['fP']['fZ'],
                                    't' : data[var]['fE']})
                # convert x,y,z,t to pt, eta, phi, m
                pt = p4.rho # transverse momentum
                eta = p4.eta # pseudorapidity
                phi = p4.phi # azimuthal angle
                m = p4.tau # mass


    

    # Print a message about the successful run.
    logger.info("n2huff run successfully.")
    logger.info("-----------------------------------------------------------")

# Call the main function.
if __name__ == "__main__":
    main()
