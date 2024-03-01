import pandas as pd
import numpy as np
import sys
import json

def change_structure(infile, dict_file, outfile):
    necessary_cols = ["PageID", "PageTitle", "ATELNO"]
    scores_ = ["SearchScore", "LevenshteinScore", "GraphScore", "OntologyLocalScore", "OntologyGlobalScore", "KeywordsScore", "MixedScore"]
    
    with open(dict_file, "r") as fi:
        dict_uri_int = json.load(fi)
            
    df_in = pd.read_csv(infile)
    df_in.dropna(inplace=True)
    atels  = np.unique(df_in["ATELNO"].values)
    
    dict_out = {"PageID":[], "PageTitle":[], "ATELNO":[], "SearchScore":[]}
    
    dict_out["ATELNO"]    = df_in["ATELNO"].values
    dict_out["PageTitle"] = df_in["Telescopes"].values
    
    for uri_ in df_in["URI"].values:
        dict_out["PageID"].append(3 * dict_uri_int[uri_])
        
    for score_ in scores_:
        dict_out[score_] = [1] * len(dict_out["ATELNO"])
    
    dict_out["PageIDCounts"] = [-2] * len(dict_out["ATELNO"])
    
    df_out = pd.DataFrame(dict_out)
    df_out.to_csv(outfile)
    
    
if __name__ == "__main__":
    # infile = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_TELESCOPES_TRIPLE_CLEAN.csv"
    # outfile = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_TELESCOPES_AS_CONCEPTS.csv"
    infile    = sys.argv[1]
    dict_file = sys.argv[2]
    outfile   = sys.argv[3]
    change_structure(infile, dict_file, outfile)