import pandas as pd
import numpy as np
import json
import re
import sys


def rule_based_class_detector(simbad_node_file, atel_text):
    df = pd.read_csv(simbad_node_file)
    pattern_list = list(df["Description"].values)
    
    atel_classes = []

    for pattern in pattern_list:    
        for m in re.finditer( f"\\b{pattern.lower()}\\b", atel_text):
            source_ = m.group(0)
            atel_classes.append(source_)

    return atel_classes


def source_class(atel_sources, simbad_node_file):

    df_in = pd.read_csv(atel_sources)
    df_in.dropna(inplace=True)
    df_dict = pd.read_csv(simbad_node_file)

    class_list = []  
    
    otypes_  = df_in["OTYPE"].values
    for otypes in otypes_:
        for otype in set(otypes.split("|")):
            class_list.append(otype)

    out_class_list = []
    for otype in set(class_list):
        if "?" in otype:
            out_class_list.append(otype)
        classes = df_dict["Description"][df_dict["Id"]==otype].values
        if len(classes) != 0:
            out_class_list.append(classes[0])
        
    return out_class_list
