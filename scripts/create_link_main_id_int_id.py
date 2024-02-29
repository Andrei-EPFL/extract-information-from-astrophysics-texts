import pandas as pd
import numpy as np
import sys
import json

def main_id_to_int_id(infile, outfile):
    df_in = pd.read_csv(infile)
    df_in.dropna(inplace=True)
    main_ids  = np.unique(df_in["Main ID (Simbad/TNS)"].values)
        
    dict_out = {}
    for i, main_id in enumerate(main_ids):
        dict_out[main_id] = -i
    
    with open(outfile, "w") as fp:
        json.dump(dict_out , fp, indent=4)
    
if __name__ == "__main__":
    infile  = sys.argv[1]
    outfile = sys.argv[2]
    main_id_to_int_id(infile, outfile)