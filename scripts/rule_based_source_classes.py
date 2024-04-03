import pandas as pd
import numpy as np
import json
import re
import sys


def rule_based_class_detector(pattern_list, file_atels, file_atel_sources):
    df_atels   = pd.read_csv(file_atels)
    atels_ = df_atels["atelno"].values
    all_sources = []
    counter = 0
    
    for i, atel_ in enumerate(atels_):
        # atel_text = df_atels["Text processed"][df_atels["number"]==atel_].values[0].lower()
        atel_text = df_atels["body"][df_atels["atelno"]==atel_].values[0].lower()

        atel_sources = []
        dict_data = {}

        for pattern in pattern_list:    
            for m in re.finditer( f"\\b{pattern.lower()}\\b", atel_text):
                source_ = m.group(0)
                
               
                atel_sources.append(source_)
                all_sources.append(source_)

        if len(atel_sources) != 0:
            atel_sources = list(set(atel_sources))
            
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


if __name__ == "__main__":

    
    # file_atels   = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"
    file_atels             = sys.argv[1]
    
    # simbad_node_file       = "../data/simbad_otypes_nodes.csv"
    simbad_node_file       = sys.argv[2]
    
    # file_atel_class      = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_CLASSES.csv"
    file_atel_class      = sys.argv[3]
    
    df = pd.read_csv(simbad_node_file)
    pattern_list = list(df["Description"].values)
    
    rule_based_class_detector(pattern_list, file_atels, file_atel_class)

