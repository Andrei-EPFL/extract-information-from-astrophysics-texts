import pandas as pd
import numpy as np
import json
import re
import sys


def get_index(df_dict, list_new_reg, list_classes_source):
    index_classes_sources = []
    index_new_reg = []
    for class_ in list_classes_source:
        index_classes_sources += df_dict[df_dict["Description"] == class_].index.to_list()
    
    df_low = df_dict.apply(lambda x: x.astype(str).str.lower())
    
    for class_ in list_new_reg:
        index_new_reg += df_low[df_low["Description"] == class_].index.to_list()
    
    if len(index_new_reg)!=len(list_new_reg):
        print(index_classes_sources, index_new_reg)
        print(list_classes_source, list_new_reg)
    
    return index_classes_sources, index_new_reg


def combine_classes(file_atels, file_atel_regex_classes, file_atel_source_classes, simbad_node_file, outfile):
    df_atels   = pd.read_csv(file_atels)
    # atels_ = df_atels["number"].values
    atels_ = df_atels["atelno"].values
    
    df_class_regex = pd.read_csv(file_atel_regex_classes)
    df_class_source_classes = pd.read_csv(file_atel_source_classes)
    df_dict = pd.read_csv(simbad_node_file)

    dict_out = {"ATELNO": [], "Source Class": [], "Unique ID": []}
    for i, atel_ in enumerate(atels_):
        list_classes_regex  = list(df_class_regex.loc[df_class_regex["ATELNO"] == atel_]["Sources"].values)
        list_classes_source = list(df_class_source_classes.loc[df_class_source_classes["ATELNO"] == atel_]["Classes"].values)
        list_new_reg = []

        for class_reg in list_classes_regex:
            if class_reg == "microlensing event":
                class_reg = "(micro)lensing event"
            exists = 0
            for class_source in list_classes_source:
                if class_reg == class_source.lower():
                    exists = 1
            
            if exists == 0:
                list_new_reg.append(class_reg)
                exists = 0

        index_classes_sources, index_new_reg = get_index(df_dict, list_new_reg, list_classes_source)
        
        dict_out["Source Class"] += list_new_reg + list_classes_source
        dict_out["ATELNO"] += [atel_] * len(list_new_reg + list_classes_source)
        dict_out["Unique ID"] += index_new_reg + index_classes_sources
    
    df_out = pd.DataFrame(dict_out)
    df_out.to_csv(outfile)
      

if __name__ == "__main__":

    # file_atels               = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"
    file_atels                 = sys.argv[1]
    
    # file_atel_regex_classes    = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_CLASSES.csv"
    file_atel_regex_classes      = sys.argv[2]
    
    # file_atel_source_classes = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_SOURCE_CLASSES_MAIN_ID_OTYPE.csv"
    file_atel_source_classes = sys.argv[3]
    
    simbad_node_file       = sys.argv[4]

    outfile                  = sys.argv[5]
    
    combine_classes(file_atels, file_atel_regex_classes, file_atel_source_classes, simbad_node_file, outfile)
