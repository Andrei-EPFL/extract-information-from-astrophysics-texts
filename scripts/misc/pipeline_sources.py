import pandas as pd
import numpy as np
import json
import re
import sys
import os
import time
from astroquery.simbad import Simbad
from query_tns_aux import query_tns_survey_name, parse_data, query_tns_main_name

data_path = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/"

def query_simbad(name):
    Simbad.remove_votable_fields("coordinates")
    Simbad.add_votable_fields("otypes")
        
    table_ids = Simbad.query_objectids(name)
    table_obj = Simbad.query_object(name)

    dict_data = {}
    path = f"{data_path}/query_simbad/"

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

    dict_data[name] = {"IDs": list_ids, "MAIN_ID": main_id, "OTYPES": otype_}
    
    if not os.path.isfile(path + f"/{name}.json"):
        with open(path + f"/{name}.json", "w") as f:
            print("Simbad", name)
            json.dump(dict_data , f, indent=4)

    return dict_data
        

def query_tns(name):
    dict_data = {}
    path = f"{data_path}/query_tns/"
    
    if ((name[0:3] == "at2") or (name[0:2] == "sn")):
        my_text = query_tns_main_name(name[2:])
    else:
        my_text = query_tns_survey_name(name)

    if not os.path.isfile(path + f"/{name}.txt"):
        with open(path + f"/{name}.txt", "w") as f:
            print("TNS", name)
            f.write(my_text)

    time.sleep(5)

    main_id, list_ids, list_otypes = parse_data(my_text)

    if list_otypes == None:
        otype_ = None
    elif len(list_otypes) == 1:
        otype_ = list_otypes[0]
    else:
        otype_ = '|'.join(list_otypes)
    dict_data[name] = {"IDs": list_ids, "MAIN_ID": main_id, "OTYPES": otype_}
    
    return dict_data
    
def create_pattern_list():
    pattern_list = []
    pattern_list += ["\\b(ngc) *?([0-9]{1,4})\\b", "\\b(m) *?([0-9]{1,3})\\b"]
    pattern_list += ["\\b(icecube|grb|frb|pks|mrk|hawc|maxi|gw)([ -]?)([0-9\\.\\-\\+]{2,}[a-z]?)\\b"]
    pattern_list += ["\\b(ic)([ -]?)([0-9]{1,4})\\b"]
    pattern_list += ["\\b(at|sn) *?([1-2]{1}[0-9]{3}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(ztf) *?([0-9]{2}[a-z]{7})\\b"]
    pattern_list += ["\\b(atlas)([0-9]{2}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(at|sn) *?([1-2]{1}[0-9]{3}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(gaia) *?([1-2]{1}[0-9]{1}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(ps) *?([1-2]{1}[0-9]{1}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(pnv) *?(j[0-9]{8}\\+[0-9]{7})\\b"]
    pattern_list += ["\\b(ugc) *?([0-9]{1,5})\\b"]
    pattern_list += ["\\b(maxi) *?(j[0-9]{4}\\+[0-9]{3})\\b"]
    pattern_list += ["\\b(asas)([ -]?)(sn)([ -]?)([0-9]{2}[a-z]{2,3})\\b"]

    pattern_list += ["\\b(tcp) *?(j[0-9]{8}\\+[0-9]{7})\\b"]
    pattern_list += ["\\b(m31n) *?([0-9]{4})-([0-9]{2}[a-z]{1})\\b"]
    pattern_list += ["\\b(ptf) *?([0-9]{2}[a-z]{1,4})\\b"]

    pattern_list += ["\\b(rx) *?(j[0-9]{4}\\.[0-9]{1}\\+[0-9]{4})\\b"]
    pattern_list += ["\\b(rx) *?(j[0-9]{6}\\+[0-9]{5})\\b"]
    pattern_list += ["\\b(rx) *?(j[0-9]{6}\\.[0-9]{1}\\+[0-9]{6})\\b"]
    
    pattern_list += ["\\b(4c) *?(\\+[0-9]{2}\\.[0-9]{2}\\.[0-9]{1})\\b", "\\b(4c) *?(\\+[0-9]{2}\\.[0-9]{2})\\b"]
    pattern_list += ["\\b([0-4]{1}fgl) *?(j[0-9]{4}\\.[0-9]{1}\\+[0-9]{4})\\b"]
    pattern_list += ["\\b([0-4]{1}fgl) *?(j[0-9]{4}\\.[0-9]{1}\\+[0-9]{4})[a-z]{1}\\b"]
    pattern_list += ["\\b(2mass) *?(j[0-9]{6}\\.[0-9]{2}\\+[0-9]{6}\\.[0-9])\\b", "\\b(2mass) *?(j[0-9]{8}\\+[0-9]{7})\\b"]
    pattern_list += ["\\b(2mass) *?(j[0-9]{6}\\.[0-9]{2}\\-[0-9]{6}\\.[0-9])\\b", "\\b(2mass) *?(j[0-9]{8}\\-[0-9]{7})\\b"]
    pattern_list += ["\\b(leda) *?([0-9]{6})\\b"]
    
    return pattern_list

def rule_based_source_detector(atel_, atel_text, file_atel_sources, dict_path):
    pattern_list = create_pattern_list()
    
    scores_ = ["SearchScore", "LevenshteinScore", "GraphScore", "OntologyLocalScore", "OntologyGlobalScore", "KeywordsScore", "MixedScore"]
    with open(dict_path, "r") as fp:
        dict_names_types = json.load(fp)
    
    atel_sources = []
    dict_data = {}

    for pattern in pattern_list:    
        for m in re.finditer(pattern, atel_text):
            source_ = m.group(0).replace(" ","")

            if "asas" in source_:
                source_ = source_.replace("-", "")
                source_ = source_.replace("sn", "sn-")

            atel_sources.append(source_)

    if len(atel_sources) != 0:
        atel_sources = list(set(atel_sources))
        if "at2018xyz" in atel_sources:
            atel_sources.remove("at2018xyz")
        if "asassn18xx" in atel_sources:
            atel_sources.remove("asassn18xx")

        if len(atel_sources) != 0:
            
            otype_list = []
            mainid_list = []
            for source_name in atel_sources:
                if source_name in dict_names_types.keys():
                    mainid_list.append(dict_names_types[source_name]["MAIN_ID"])
                    otype_list.append(dict_names_types[source_name]["OTYPES"])
                    
                else:
                    dict_simbad = query_simbad(source_name)
                    print("Simbad", dict_simbad)
                    mainid_list.append(dict_simbad[source_name]["MAIN_ID"])
                    otype_list.append(dict_simbad[source_name]["OTYPES"])
                    
                    if dict_simbad[source_name]["MAIN_ID"] == None:
                        dict_tns = query_tns(source_name)
                        print("TNS", dict_tns)
                        mainid_list.append(dict_tns[source_name]["MAIN_ID"])
                        otype_list.append(dict_tns[source_name]["OTYPES"])
            
            dict_data = {"ATELNO": [atel_] * len(atel_sources), "Raw Source Name": atel_sources, "PageTitle": mainid_list, "OTYPE": otype_list}
            for score_ in scores_:
                dict_data[score_] = [1] * len(dict_data["ATELNO"])

            dict_data["PageIDCounts"] = [-1] * len(dict_data["ATELNO"])

            df_save = pd.DataFrame(dict_data)
            df_save.to_csv(file_atel_sources)
