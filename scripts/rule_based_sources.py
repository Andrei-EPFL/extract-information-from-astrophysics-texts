import pandas as pd
import numpy as np
import json
import re
import sys

## To add:
## [hb89]0234+285 also known as BZQJ0237+2848, (ATEL12321)
#DES17E1ckd

def create_patter_list():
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
    
    #new from lm-astronomy
    pattern_list += ["\\b(lsq12) *?([a-z]{3})\\b"]
    pattern_list += ["\\b(des14) *?([a-z]{1}[0-9]{1})\\b"]
    
    
    return pattern_list

def rule_based_source_detector(pattern_list, file_atels, file_atel_sources, file_allunique_sources):
    df_atels   = pd.read_csv(file_atels)
    # atels_ = df_atels["number"].values
    atels_ = df_atels["atelno"].values
    all_sources = []
    counter = 0
    for i, atel_ in enumerate(atels_):
        # atel_text = df_atels["Text processed"][df_atels["number"]==atel_].values[0].lower()
        atel_text = df_atels["body"][df_atels["atelno"]==atel_].values[0].lower()

        atel_sources = []
        dict_data = {}

        for pattern in pattern_list:    
            for m in re.finditer(pattern, atel_text):
                source_ = m.group(0).replace(" ","")
                
                if "asas" in source_:
                    source_ = source_.replace("-", "")
                    source_ = source_.replace("sn", "sn-")

                atel_sources.append(source_)
                all_sources.append(source_)

        if len(atel_sources) != 0:
            atel_sources = list(set(atel_sources))
            if "at2018xyz" in atel_sources:
                atel_sources.remove("at2018xyz")
            if "asassn18xx" in atel_sources:
                atel_sources.remove("asassn18xx")
            
            if len(atel_sources) != 0:
                dict_data = {"ATELNO": [atel_] * len(atel_sources), "Sources": atel_sources}
                df_data = pd.DataFrame(dict_data)
                
                if counter == 0:
                    df_save = df_data
                    counter += 1
                else:
                    df_save = pd.concat([df_save, df_data], ignore_index=True)
                    counter += 1

    if len(all_sources) != 0:
        df_save.to_csv(file_atel_sources)

        all_sources = list(set(all_sources))

        if "at2018xyz" in all_sources:
            all_sources.remove("at2018xyz")
        if "asassn18xx" in all_sources:
            all_sources.remove("asassn18xx")

        print(len(all_sources))

        dict_tmp = {"Sources": all_sources}
        df_tmp = pd.DataFrame(dict_tmp)
        df_tmp.to_csv(file_allunique_sources, index=False)


if __name__ == "__main__":
    pattern_list = create_patter_list()
    
    # file_atels   = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"
    file_atels             = sys.argv[1]
    # file_atel_sources      = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_SOURCES.csv"
    file_atel_sources      = sys.argv[2]
    # file_allunique_sources = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/list_all_unique_sources.csv"
    file_allunique_sources = sys.argv[3]
    rule_based_source_detector(pattern_list, file_atels, file_atel_sources, file_allunique_sources)

