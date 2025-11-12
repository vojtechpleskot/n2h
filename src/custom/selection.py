import awkward as ak
from n2huff.utils import read_vector, read


def wmunu(ttree, akarr):

    # Start with a mask that selects all events.
    mask = ak.Array([True] * len(akarr))

    # Read the tau 4-vector and convert it to a vector object
    read_vector(ttree, akarr, "tau_p4")

    # Require exactly one tau in the event.
    read(ttree, akarr, "n_taus")
    mask = mask & (akarr["n_taus"] == 1)

    # Require exactly one muon in the event.
    read(ttree, akarr, "n_muons")
    mask = mask & (akarr["n_muons"] == 1)

    # Require opposite sign between tau and muon.
    read(ttree, akarr, "lep_0_q")
    read(ttree, akarr, "tau_q")
    mask = mask & (akarr["lep_0_q"] * akarr["tau_q"] > 0)

    # Require tau pT > 20 GeV.
    mask = mask & (akarr["tau_p4"].pt > 20.0)

    return mask