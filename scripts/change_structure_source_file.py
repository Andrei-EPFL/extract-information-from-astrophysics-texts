import pandas as pd
import numpy as np
import sys

def change_structure(infile, outfile):
    necessary_cols = ["PageID", "PageTitle", "ATELNO"]
    scores_ = ["SearchScore", "LevenshteinScore", "GraphScore", "OntologyLocalScore", "OntologyGlobalScore", "KeywordsScore", "MixedScore"]

    df_in = pd.read_csv(infile)
    df_in.dropna(inplace=True)
    atels  = np.unique(df_in["ATELNO"].values)
    
    dict_out = {"PageID":[], "PageTitle":[], "ATELNO":[], "SearchScore":[]}
    for atel_ in atels:
        df_tmp = df_in[df_in["ATELNO"]==atel_]
        sources_ = np.unique(df_tmp["Main ID (Simbad)"])
        dict_out["PageTitle"] += list(sources_)
        dict_out["ATELNO"] += len(sources_) * [atel_]
    
    
    for score_ in scores_:
        dict_out[score_] = [1] * len(dict_out["ATELNO"])
    
    dict_out["PageID"] = - np.arange(0, len(dict_out["ATELNO"]), 1)
    dict_out["PageIDCounts"] = [-1] * len(dict_out["ATELNO"])
    
    df_out = pd.DataFrame(dict_out)
    df_out.to_csv(outfile)
    
    
if __name__ == "__main__":
    infile  = sys.argv[1]
    outfile = sys.argv[2]
    change_structure(infile, outfile)