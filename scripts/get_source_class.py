import pandas as pd
import numpy as np
import sys


def source_class(atel_sour_otype, atel_sour_conc, otype_label, outfile):
    
    df_in = pd.read_csv(atel_sour_conc)
    atels = np.unique(df_in["ATELNO"].values)
    df_dict = pd.read_csv(otype_label)
    df_sour_otype = pd.read_csv(atel_sour_otype)

    dict_out = {"ATELNO":[], "Classes":[]}

    for atel_ in atels:
        
        df_atel = df_in.loc[df_in["ATELNO"] == atel_].reset_index(drop=True)
    
        df_tmp = df_sour_otype.loc[df_sour_otype["ATELNO"]==atel_].reset_index(drop=True)

        class_list = []  
        for j in range(len(df_atel)):
            pageTitle = df_atel["PageTitle"][j]
            # print(pageTitle)
            df_aux  = df_tmp.loc[df_tmp["Main ID (Simbad/TNS)"] == pageTitle]

            main_id = df_aux["Main ID (Simbad/TNS)"].values[0]
            otypes  = df_aux["OTYPE (Simbad/TNS)"].values[0]
            raw_id  = df_aux["Raw Source Name"].values[0]
        
            for otype in set(otypes.split("|")):
                classes = df_dict["Description"][df_dict["Id"]==otype].values
                if len(classes) != 0:
                    class_list.append(classes[0])
                # print(atel_, main_id, otypes.split("|"), otype, classes)
            
        dict_out["Classes"] += list(set(class_list))
        dict_out["ATELNO"] += len(list(set(class_list))) * [atel_]
        

    df_out = pd.DataFrame(dict_out)
    df_out.to_csv(outfile)
    
    
if __name__ == "__main__":
    data_path = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/"
    
    # atel_sour_conc  = f"{data_path}/ATEL_SOURCES_AS_CONCEPTS.csv" 
    atel_sour_conc  = sys.argv[1] 
    # atel_sour_otype = f"{data_path}/ATEL_SOURCES_MAIN_ID_OTYPE.csv" 
    atel_sour_otype = sys.argv[2] 
    # otype_label = f"{data_path}/simbad_otypes_nodes.csv"
    otype_label = sys.argv[3]
    
    # outfile   = f"{data_path}/ATEL_SOURCE_CLASSES_MAIN_ID_OTYPE.csv"
    outfile   = sys.argv[4]

    source_class(atel_sour_otype, atel_sour_conc, otype_label, outfile)