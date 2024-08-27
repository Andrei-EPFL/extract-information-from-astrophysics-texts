import pandas as pd
import numpy as np
import json
import sys
import time
import os
from astroquery.simbad import Simbad


def correct_names_simbad(infile, outfile, reffile):
    df_raw_names = pd.read_csv(infile)
    Simbad.remove_votable_fields("coordinates")
    Simbad.add_votable_fields("otypes")
    
    if os.path.isfile(reffile):
        with open(reffile, "r") as fi:
            dict_complete = json.load(fi)
    else:
        dict_complete = {}
    
    dict_new = {}
    check_sources = []
    counter = 0
    for i, name in enumerate(df_raw_names["Sources"]):
        if os.path.isfile(reffile) and name in dict_complete.keys():
            if dict_complete[name]["MAIN_ID"] == None:
                counter += 1
                # check_sources.append(name)
                
        else:
            check_sources.append(name)

    N_sources = len(check_sources)
    if N_sources <= 100:
        result = Simbad.query_objects(check_sources)

        if result:
            df_result = result.to_pandas()
            main_ids = df_result["MAIN_ID"].values
            otypes_  = df_result["OTYPES"].values
            indx_raw_source_ = df_result["SCRIPT_NUMBER_ID"].values

            for jj, idx in enumerate(indx_raw_source_):
                dict_new[check_sources[idx - 1]] = {"MAIN_ID": main_ids[jj], "OTYPES": otypes_[jj]}

            with open(outfile, "w") as fp:
                json.dump(dict_new , fp, indent=4)
    else:
        for mult_ in range(0, int(N_sources / 100) + 1):
            max_ = N_sources
            
            if (mult_ + 1) * 100 < max_:
                max_ = (mult_ + 1) * 100
                
            sources_tmp = check_sources[mult_ * 100: max_]
            result = Simbad.query_objects(sources_tmp)

            if result:
                df_result = result.to_pandas()
                main_ids = df_result["MAIN_ID"].values
                otypes_  = df_result["OTYPES"].values
                indx_raw_source_ = df_result["SCRIPT_NUMBER_ID"].values

                for jj, idx in enumerate(indx_raw_source_):
                    dict_new[check_sources[idx - 1]] = {"MAIN_ID": main_ids[jj], "OTYPES": otypes_[jj]}
            time.sleep(5)
        with open(outfile, "w") as fp:
            json.dump(dict_new , fp, indent=4)
#         print(i)
#         table_ids = Simbad.query_objectids(name)
#         table_obj = Simbad.query_object(name)

#         list_ids = None
#         main_id  = None
#         otype_   = None
#         if table_ids:
#             df_ids = table_ids.to_pandas()            
#             list_ids = list(df_ids["ID"].str.decode("utf-8").values)
#         if table_obj:
#             df_obj  = table_obj.to_pandas()
#             main_id = df_obj["MAIN_ID"].values[0]
#             otype_  = df_obj["OTYPES"].values[0]
#             print(main_id, otype_)
        
#         dict_complete[name] = {"IDs": list_ids, "MAIN_ID": main_id, "OTYPES": otype_}

#     with open(outfile, "w") as fp:
#         json.dump(dict_complete , fp, indent=4)
    print(len(check_sources), counter)
        
if __name__ == "__main__":
    infile  = sys.argv[1]
    outfile = sys.argv[2]
    reffile = "../data/dictionary_names_otypes.json"

    correct_names_simbad(infile, outfile, reffile)

