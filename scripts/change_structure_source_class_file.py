import pandas as pd
import numpy as np
import sys
import json

def change_structure(infile, outfile):
    necessary_cols = ["PageID", "PageTitle", "ATELNO"]
    scores_ = ["SearchScore", "LevenshteinScore", "GraphScore", "OntologyLocalScore", "OntologyGlobalScore", "KeywordsScore", "MixedScore"]
    
            
    df_in = pd.read_csv(infile)
    df_in.dropna(inplace=True)
    
    
    dict_out = {"PageID":[], "PageTitle":[], "ATELNO":[], "SearchScore":[]}
    
    dict_out["ATELNO"]    = df_in["ATELNO"].values
    dict_out["PageTitle"] = df_in["Source Class"].values
    dict_out["PageID"]    = -(3 * df_in["Unique ID"].values + 2)
    
        
    for score_ in scores_:
        dict_out[score_] = [1] * len(dict_out["ATELNO"])
    
    dict_out["PageIDCounts"] = [-3] * len(dict_out["ATELNO"])
    
    df_out = pd.DataFrame(dict_out)
    df_out.to_csv(outfile)
    
    
if __name__ == "__main__":
    infile    = sys.argv[1]
    outfile   = sys.argv[2]
    change_structure(infile, outfile)