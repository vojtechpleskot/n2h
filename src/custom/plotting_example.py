"""
Plotting functions to display Data vs. RealTau plots.
"""

import n2huff.utils
import pickle
import hist
import matplotlib.pyplot as plt
import mplhep
from atlasify import atlasify
import os

def plot_data_vs_realtau(histos_file, output_dir, logger):
    """
    Plot Data vs. RealTau histograms.

    Parameters
    ----------
    histos_file : str
        Path to the pickle file containing histograms.
    output_dir : str
        Directory to save the plots.
    logger : logging.Logger
        Logger for logging messages.
    """

    # Create the output directory if it does not exist.
    os.makedirs(output_dir, exist_ok = True)

    # Load histograms from the pickle file
    with open(histos_file, "rb") as f:
        histos = pickle.load(f)

    # Get the histogram name template.
    # The sample name is replaced by `{}` to allow for easy formatting.
    names = n2huff.utils.find_deepest_keys(histos)

    # Loop over the histogram names and plot Data vs. RealTau.
    for name in names:

        # Retrieve histograms
        data_histo = histos["Data"][name.format("Data")][::hist.rebin(2)]
        realtau_histo = histos["RealTau"][name.format("RealTau")][::hist.rebin(2)]

        # Increase the font size of the plot.
        with plt.style.context({'font.size': 24}):

            # Create a figure with a single subplot.
            fig, ax1 = plt.subplots(1, 1, figsize=(12, 8))

            # Plot the uncertainty band corresponding to the stack of templates.
            stack = [realtau_histo]
            mplhep.histplot(realtau_histo, ax = ax1, label = "Unc.",
                            histtype = "band", color = "gray", alpha = 0.3,
                            hatch = "",)
            mplhep.histplot(stack, ax = ax1,
                            label = ["Real"],
                            color = ["gold"],
                            histtype = "fill", stack = True)

            # Plot the Data histogram as black points with vertical error bars.
            mplhep.histplot(data_histo, ax = ax1, label = "Data",
                            histtype = "errorbar", color = "black",
                            marker = "o", markersize = 8,)
            
            # Remove the x-axis label from the top plot.
            ax1.set_xlabel("q/g score", loc = "right", labelpad = 10.)
                
            # Swap the first and the last legend entries.
            handles, labels = ax1.get_legend_handles_labels()
            handles = [handles[-1]] + handles[1:-1] + [handles[0]]
            labels  = [labels[-1]] + labels[1:-1] + [labels[0]]

            # Create the legend.
            ax1.legend(labels = labels, handles = handles)

            # Set the y-axes limits.
            ax1.set_ylim(bottom = 0)

            # Set the y-axis label.
            ax1.set_ylabel("Events", loc = "top", labelpad = 10.)

            # Apply the ATLAS style.
            atlas_label = "Internal"
            text = r"140 fb^{-1}, \sqrt{s} = 13 TeV"
            # text += f'\n{opts.samples[sr]["label"]}, {phase_space_bin_label(bin, variables_order, variables_info)}'
            # if subtext:
            #     text += f'\n{subtext}'
            atlasify(axes = ax1, atlas = atlas_label, subtext = text, offset = 10., indent = 10.,
                    font_size = 24, label_font_size = 24, sub_font_size = 24,
                    enlarge = 1.3)

            # Change the space between the right y-axis and the plot.
            # Apply subplot adjustments before plotting.
            fig.subplots_adjust(left = 0.13, bottom = 0.13)

            # Save the plot.
            plt.savefig(f'{output_dir}/{name.format("")}.png')
            plt.close()

    return