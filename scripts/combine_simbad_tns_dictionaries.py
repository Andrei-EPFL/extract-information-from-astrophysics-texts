import pandas as pd
import numpy as np
import json
import sys
import os
from astroquery.simbad import Simbad


def combine_dict(infile_1, infile_2, outfile):
    
    if os.path.isfile(infile_1):
        with open(infile_1, "r") as fi:
            dict_1 = json.load(fi)
    
    if os.path.isfile(infile_2):
        with open(infile_2, "r") as fi:
            dict_2 = json.load(fi)
    
    dict_complete = {}
        
    for i, name in enumerate(dict_1.keys()):
        if name in dict_complete.keys():
            continue
        print(i)
        dict_complete[name] = {"IDs": dict_1[name]["IDs"], "MAIN_ID": dict_1[name]["MAIN_ID"], "OTYPES": dict_1[name]["OTYPES"]}

    for i, name in enumerate(dict_2.keys()):
        if name in dict_complete.keys() and dict_complete[name]["MAIN_ID"] != None:
            continue
        print(i)
        dict_complete[name] = {"IDs": dict_2[name]["IDs"], "MAIN_ID": dict_2[name]["MAIN_ID"], "OTYPES": dict_2[name]["OTYPES"]}

    with open(outfile, "w") as fp:
        json.dump(dict_complete , fp, indent=4)
        
        
if __name__ == "__main__":
    infile_1  = sys.argv[1]
    infile_2  = sys.argv[2]
    outfile = sys.argv[3]

    combine_dict(infile_1, infile_2, outfile)

