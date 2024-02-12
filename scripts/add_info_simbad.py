import pandas as pd
import numpy as np
import json
from astroquery.simbad import Simbad


def correct_names_simbad(infile, outfile):
    df_raw_names = pd.read_csv(infile)
    dict_complete = {}
    Simbad.remove_votable_fields("coordinates")
    Simbad.add_votable_fields("otypes")
    
    for i, name in enumerate(df_raw_names["Sources"]):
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
    outfile = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/dictionary_names_otypes.json"
    infile  = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/list_sources.csv"
    correct_names_simbad(infile, outfile)

