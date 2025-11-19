import awkward as ak
from n2huff.utils import read_vector, read

def wmunu(ttree, akarr, is_data):

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if is_data:
        return weight
    
    # Apply the MC event weight
    read(ttree, akarr, "weight_mc")
    weight = weight * akarr["weight_mc"]

    # Apply pileup weight if available
    read(ttree, akarr, "NOMINAL_pileup_combined_weight")
    weight = weight * akarr["NOMINAL_pileup_combined_weight"]

    return weight

def xs_weight(ttree, akarr, is_data):

    # Start with all event weights set to 1.0
    weight = ak.Array([1.0] * len(akarr))

    # Return weight of 1.0 for data
    if is_data:
        return weight

    # Apply the cross-section weight
    read(ttree, akarr, "AMI_cross_section")
    weight = weight * akarr["AMI_cross_section"]

    # Apply the filter efficiency weight
    read(ttree, akarr, "filter_efficiency")
    weight = weight * akarr["filter_efficiency"]

    # Apply the k-factor weight
    read(ttree, akarr, "kfactor")
    weight = weight * akarr["kfactor"]

    # # The code below is commented out, as cross_section = AMI_cross_section * filter_efficiency * kfactor
    # # However, there is doubt about whether the kfactor is really included in the cross_section variable or not.
    # # Apply the cross_section weight
    # read(ttree, akarr, "cross_section")
    # weight = weight * akarr["cross_section"]

    return weight