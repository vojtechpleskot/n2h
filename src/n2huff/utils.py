import vector
import awkward as ak

def read_vector(ttree, akarr, var):

    # Do nothing if the variable is already in the akarr dictionary.
    if var in akarr.fields:
        return
    
    # To ease conversion to vector objects
    vector.register_awkward()

    # Read the tau 4-vector from the ttree.
    p4 = ttree[var].array(library = "ak")

    # Read the tau 4-vector and convert it to a vector object
    v = ak.zip({
            'px' : p4['fP']['fX'],
            'py' : p4['fP']['fY'],
            'pz' : p4['fP']['fZ'],
            'E'  : p4['fE']},
            with_name = "Momentum4D")
    
    # Store the vector object in the akarr dictionary.
    akarr[var] = v

    return

def read(ttree, akarr, var):
    if var not in akarr.fields:
        akarr[var] = ttree[var].array(library = "ak")
    return