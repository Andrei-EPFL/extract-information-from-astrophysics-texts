import pandas as pd
import numpy as np
import json
import re
import sys



def rule_based_telescope_detector(pattern_list, file_atels, file_atel_sources):
    dict_s, dict_t, dict_o = create_dict()

    df_atels   = pd.read_csv(file_atels)
    atels_ = df_atels["number"].values
    
    exists_df_save = 0
    for i, atel_ in enumerate(atels_):
        atel_text = df_atels["Text processed"][df_atels["number"]==atel_].values[0].lower()

        atel_tso = []
        dict_data = {}

        for key in dict_t.keys():    
            exists_full = 0
            exists_name = 0

            for m in re.finditer("\\b" + dict_t[key]["full"].lower() + "\\b", atel_text):
                source_ = m.group(0)#.replace(" ","")
                atel_tso.append(source_)
                exists_full = 1

            if dict_t[key]["name"] and exists_full == 0:
                for m in re.finditer("\\b" + dict_t[key]["name"].lower() + "\\b", atel_text):
                    source_ = m.group(0)#.replace(" ","")
                    atel_tso.append(source_)
                    exists_name = 1

            if exists_full == 0 and exists_name == 0:
                for m in re.finditer("\\b" + key.lower() + "\\b", atel_text):
                    source_ = m.group(0)#.replace(" ","")
                    atel_tso.append(source_)

            
                
        if len(atel_tso) != 0:
            atel_tso = list(set(atel_tso))
            
            dict_data = {"ATELNO": [atel_] * len(atel_tso), "Telescopes": atel_tso}
            df_data = pd.DataFrame(dict_data)
                
            if exists_df_save == 0:
                df_save = df_data
                exists_df_save = 1
            else:
                df_save = pd.concat([df_save, df_data], ignore_index=True)
    
    df_save.to_csv(file_atel_sources)

if __name__ == "__main__":
    
    file_atels        = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"
    # file_atels             = sys.argv[1]
    file_atel_telescopes = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_TELESCOPES_TURTLE.csv"
    # file_atel_sources      = sys.argv[2]
    # file_allunique_sources = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/list_all_unique_sources.csv"
    # file_allunique_sources = sys.argv[3]
    rule_based_telescope_detector(file_atels, file_atel_telescopes)

