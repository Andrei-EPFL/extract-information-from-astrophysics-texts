import pandas as pd
import numpy as np
import sys
import json

def change_structure(infile, dict_file, outfile):
    necessary_cols = ["PageID", "PageTitle", "ATELNO"]
    scores_ = ["SearchScore", "LevenshteinScore", "GraphScore", "OntologyLocalScore", "OntologyGlobalScore", "KeywordsScore", "MixedScore"]
    
    with open(dict_file, "r") as fi:
        dict_main_int = json.load(fi)
            
    df_in = pd.read_csv(infile)
    df_in.dropna(inplace=True)
    atels  = np.unique(df_in["ATELNO"].values)
    
    dict_out = {"PageID":[], "PageTitle":[], "ATELNO":[], "SearchScore":[]}
    for atel_ in atels:
        df_tmp = df_in[df_in["ATELNO"]==atel_]
        sources_ = np.unique(df_tmp["Main ID (Simbad/TNS)"])
        dict_out["PageTitle"] += list(sources_)
        dict_out["ATELNO"] += len(sources_) * [atel_]
        
        page_ids = []
        for source_ in sources_:
            page_ids.append(3 * dict_main_int[source_] + 1)
        
        dict_out["PageID"] += page_ids
        
    for score_ in scores_:
        dict_out[score_] = [1] * len(dict_out["ATELNO"])
    
    dict_out["PageIDCounts"] = [-1] * len(dict_out["ATELNO"])
    
    df_out = pd.DataFrame(dict_out)
    df_out.to_csv(outfile)
    
    
if __name__ == "__main__":
    infile   = sys.argv[1]
    dict_file = sys.argv[2]
    outfile  = sys.argv[3]
    change_structure(infile, dict_file, outfile)