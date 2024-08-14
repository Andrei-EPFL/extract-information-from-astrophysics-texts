import pandas as pd
import numpy as np
import json
import re
import sys


def create_pattern_list():
    pattern_list = []
    # pattern_list += ["\\b(ATel)([ -]?)(#[0-9]{1,6})\\b"]
    # pattern_list += ["\\b(GCN)([ -]?)(#[0-9]{1,6})\\b"]
    
    pattern_list += ["(ATel|GCN)([ -]?)#( |)[0-9]{1,6}((,([ -]?)#( |)[0-9]{1,6}){0,})"]
    
    return pattern_list

def rule_based_citation_detector(pattern_list, file_atels, file_atel_citations, file_allunique_citations):
    df_atels   = pd.read_csv(file_atels)
    atels_ = df_atels["atelno"].values
    all_citations = []
    counter = 0
    for i, atel_ in enumerate(atels_):
        atel_text = df_atels["body"][df_atels["atelno"]==atel_].values[0].lower()
        atel_text = " ".join(atel_text.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")

        atel_citations = []
        dict_data = {}

        for pattern in pattern_list:    
            for m in re.finditer(pattern.lower(), atel_text):
                detection_ = m.group(0).replace(" ", "")
                
                if re.search("atel", detection_):
                    case_= "ATEL"
                elif re.search("gcn", detection_):
                    case_ = "GCN"
                else:
                    print(detection_)
                    exit()

                for nn in re.finditer("[0-9]{1,6}", detection_):
                    number = nn.group(0)
                    value_ = case_ + " #" + number
                    atel_citations.append(value_)
                    all_citations.append(value_)
                    

        if len(atel_citations) != 0:
            atel_citations = list(set(atel_citations))
            
            if len(atel_citations) != 0:
                dict_data = {"ATELNO": [atel_] * len(atel_citations), "Cited": atel_citations}
                df_data = pd.DataFrame(dict_data)
                
                if counter == 0:
                    df_save = df_data
                else:
                    df_save = pd.concat([df_save, df_data], ignore_index=True)
                counter += 1

    if len(all_citations) != 0:
        df_save.to_csv(file_atel_citations)

        all_citations = list(set(all_citations))

        print(len(all_citations))

        dict_tmp = {"References": all_citations}
        df_tmp = pd.DataFrame(dict_tmp)
        df_tmp.to_csv(file_allunique_citations, index=False)


if __name__ == "__main__":
    pattern_list = create_pattern_list()
    
    file_atels   = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"
    # file_atels             = sys.argv[1]
    file_atel_citations      = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_REFERENCES_15999_test.csv"
    # file_atel_citations      = sys.argv[2]
    file_allunique_citations = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/list_all_unique_references_15999_test.csv"
    # file_allunique_citations = sys.argv[3]
    rule_based_citation_detector(pattern_list, file_atels, file_atel_citations, file_allunique_citations)

