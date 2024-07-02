import pandas as pd
import numpy as np
import json
import sys
import os
from astroquery.simbad import Simbad


def correct_names_simbad(infile, outfile):
    df_raw_names = pd.read_csv(infile)
    Simbad.remove_votable_fields("coordinates")
    Simbad.add_votable_fields("otypes")
    
    if os.path.isfile(outfile):
        with open(outfile, "r") as fi:
            dict_complete = json.load(fi)
    else:
        dict_complete = {}
        
    for i, name in enumerate(df_raw_names["Sources"]):
        if os.path.isfile(outfile) and name in dict_complete.keys() and dict_complete[name]["MAIN_ID"] == None:
            continue

        print(i)
        table_ids = Simbad.query_objectids(name)
        table_obj = Simbad.query_object(name)

        list_ids = None
        main_id  = None
        otype_   = None
        if table_ids:
            df_ids = table_ids.to_pandas()            
            list_ids = list(df_ids["ID"].str.decode("utf-8").values)
        if table_obj:
            df_obj  = table_obj.to_pandas()
            main_id = df_obj["MAIN_ID"].values[0]
            otype_  = df_obj["OTYPES"].values[0]
            print(main_id, otype_)
        
        dict_complete[name] = {"IDs": list_ids, "MAIN_ID": main_id, "OTYPES": otype_}

    with open(outfile, "w") as fp:
        json.dump(dict_complete , fp, indent=4)
        
        
if __name__ == "__main__":
    infile  = sys.argv[1]
    outfile = sys.argv[2]

    correct_names_simbad(infile, outfile)

