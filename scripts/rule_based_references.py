import pandas as pd
import numpy as np
import json
import re
import sys


def create_pattern_list():
    pattern_list = []
    pattern_list += ["\\b(ATel)([ -]?)(#[0-9]{1,6})\\b"]

    return pattern_list

def rule_based_source_detector(pattern_list, file_atels, file_atel_sources, file_allunique_sources):
    df_atels   = pd.read_csv(file_atels)
    atels_ = df_atels["atelno"].values
    all_sources = []
    counter = 0
    for i, atel_ in enumerate(atels_):
        atel_text = df_atels["body"][df_atels["atelno"]==atel_].values[0].lower()

        atel_sources = []
        dict_data = {}

        for pattern in pattern_list:    
            for m in re.finditer(pattern.lower(), atel_text):
                source_tmp = m.group(0).replace(" ","")
                source_ = "ATEL "+source_tmp[4:]
                atel_sources.append(source_)
                all_sources.append(source_)

        if len(atel_sources) != 0:
            atel_sources = list(set(atel_sources))
            
            if len(atel_sources) != 0:
                dict_data = {"ATELNO": [atel_] * len(atel_sources), "Cited": atel_sources}
                df_data = pd.DataFrame(dict_data)
                
                if counter == 0:
                    df_save = df_data
                else:
                    df_save = pd.concat([df_save, df_data], ignore_index=True)
                counter += 1

    if len(all_sources) != 0:
        df_save.to_csv(file_atel_sources)

        all_sources = list(set(all_sources))

        print(len(all_sources))

        dict_tmp = {"References": all_sources}
        df_tmp = pd.DataFrame(dict_tmp)
        df_tmp.to_csv(file_allunique_sources, index=False)


if __name__ == "__main__":
    pattern_list = create_pattern_list()
    
    file_atels   = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels_15999.csv"
    # file_atels             = sys.argv[1]
    file_atel_sources      = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_REFERENCES_15999.csv"
    # file_atel_sources      = sys.argv[2]
    file_allunique_sources = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/list_all_unique_references_15999.csv"
    # file_allunique_sources = sys.argv[3]
    rule_based_source_detector(pattern_list, file_atels, file_atel_sources, file_allunique_sources)

