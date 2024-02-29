import pandas as pd
import numpy as np
import json
import sys


def add_info(infile, outfile, dict_file, null_file):
    df_in = pd.read_csv(infile)
    with open(dict_file, "r") as fp:
        dict_names = json.load(fp)
    
    dict_out = {"ATELNO": [], "Raw Source Name": [], "Main ID (Simbad/TNS)": [], "OTYPE (Simbad/TNS)": []}
    dict_null = {"ATELNO": [], "Raw Source Name": []}
    
    for i in range(0, len(df_in)):
        dict_out["ATELNO"].append(df_in.iloc[i]["ATELNO"])
    
        raw_source_name = df_in.iloc[i]["Sources"]
        dict_out["Raw Source Name"].append(raw_source_name)
        dict_out["Main ID (Simbad/TNS)"].append(dict_names[raw_source_name]["MAIN_ID"])
        dict_out["OTYPE (Simbad/TNS)"].append(dict_names[raw_source_name]["OTYPES"])

        if dict_names[raw_source_name]["MAIN_ID"] == None:
            dict_null["ATELNO"].append(df_in.iloc[i]["ATELNO"])
            dict_null["Raw Source Name"].append(raw_source_name)
 
    df_out = pd.DataFrame(dict_out)
    df_out.to_csv(outfile)
    
    df_null= pd.DataFrame(dict_null)
    df_null.to_csv(null_file)
        
    
    
if __name__ == "__main__":
    infile    = sys.argv[1]
    dictfile  = sys.argv[2] 
    outfile   = sys.argv[3]
    nullfile  = sys.argv[4]
    add_info(infile, outfile, dictfile, nullfile)