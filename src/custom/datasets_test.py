from glob import glob

main_dir = "/home/plesv6am/git/n2huff/ds_test/"

def get_files(main_dir, ds_list):
    files = {}
    for ds in ds_list:
        files[ds] = glob(f"{main_dir}/{ds}/*.root*")
    return files

data = ['data/']

mc   = ['mc/']