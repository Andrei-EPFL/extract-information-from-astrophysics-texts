import pandas as pd
import numpy as np
import json
import sys
import time
import os
from astroquery.simbad import Simbad
from astropy.table import Table


def correct_names_simbad(infile, infile_gcn, outfile, reffile):
    df_raw_names     = pd.read_csv(infile)
    df_raw_names_gcn = pd.read_csv(infile_gcn)
    # Simbad.remove_votable_fields("coordinates")
    # Simbad.add_votable_fields("otypes")
    
    if os.path.isfile(reffile):
        with open(reffile, "r") as fi:
            dict_complete = json.load(fi)
    else:
        dict_complete = {}
    
    print(df_raw_names)
    print(df_raw_names_gcn)
    raw_atel = df_raw_names["Sources"].apply(str).apply(lambda x: x.encode('ascii','replace')).apply(lambda x: x.decode('ascii'))
    raw_gcn  = df_raw_names_gcn["Sources"].apply(str).apply(lambda x: x.encode('ascii','replace')).apply(lambda x: x.decode('ascii'))
    
    raw_names = set(list(raw_atel.values) + list(raw_gcn.values))
    print(len(raw_names))

    check_sources = []
    counter = 0
    for i, name in enumerate(raw_names):
        if os.path.isfile(reffile) and name in dict_complete.keys():
            if dict_complete[name]["MAIN_ID"] == None or dict_complete[name]["MAIN_ID"] == "":
                counter += 1
                # check_sources.append(name)
                
        else:
            check_sources.append(name)

    N_sources = len(check_sources)
    print(N_sources)
#     list_of_objects = Table([check_sources], names=["regex_objects"])
    
#     query = """SELECT basic."main_id", ident."id", alltypes."otypes", TAP_UPLOAD.mydata.regex_objects
#     FROM TAP_UPLOAD.mydata

#     LEFT JOIN ident
#     ON TAP_UPLOAD.mydata.regex_objects = ident."id"

#     LEFT JOIN basic
#     ON basic."oid" = ident."oidref"

#     LEFT JOIN alltypes
#     ON basic."oid" = alltypes."oidref"
#     """
#     result = Simbad.query_tap(query, mydata=list_of_objects)
#     df_result = result.to_pandas()
#     print(result)
    
    
#     for o_id, main_id, otype in zip(df_result["regex_objects"], df_result["main_id"], df_result["otypes"]):
#         dict_complete[o_id] = {"MAIN_ID": main_id, "OTYPES": otype}
    
#     with open(outfile, "w") as fp:
#         json.dump(dict_complete , fp, indent=4)    

    print(N_sources, counter)

        
if __name__ == "__main__":
    infile     = sys.argv[1]
    infile_gcn = sys.argv[2]
    outfile    = sys.argv[3]
    reffile    = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/dictionary_names_otypes.json"

    correct_names_simbad(infile, infile_gcn, outfile, reffile)


    
    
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


#     if N_sources <= 1000:
#         result = Simbad.query_objects(check_sources)

#         if result:
#             df_result = result.to_pandas()
#             main_ids = df_result["MAIN_ID"].values
#             otypes_  = df_result["OTYPES"].values
#             indx_raw_source_ = df_result["SCRIPT_NUMBER_ID"].values

#             for jj, idx in enumerate(indx_raw_source_):
#                 dict_complete[check_sources[idx - 1]] = {"MAIN_ID": main_ids[jj], "OTYPES": otypes_[jj]}

#             with open(outfile, "w") as fp:
#                 json.dump(dict_complete , fp, indent=4)
#     else:
#         for mult_ in range(0, int(N_sources / 1000) + 1):
#             max_ = N_sources
            
#             if (mult_ + 1) * 1000 < max_:
#                 max_ = (mult_ + 1) * 1000
                
#             sources_tmp = check_sources[mult_ * 1000: max_]
#             result = Simbad.query_objects(sources_tmp)

#             if result:
#                 df_result = result.to_pandas()
#                 main_ids = df_result["MAIN_ID"].values
#                 otypes_  = df_result["OTYPES"].values
#                 indx_raw_source_ = df_result["SCRIPT_NUMBER_ID"].values

#                 for jj, idx in enumerate(indx_raw_source_):
#                     dict_complete[check_sources[idx - 1]] = {"MAIN_ID": main_ids[jj], "OTYPES": otypes_[jj]}
#             time.sleep(5)
#         with open(outfile, "w") as fp:
#             json.dump(dict_complete , fp, indent=4)
