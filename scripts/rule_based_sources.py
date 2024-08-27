import pandas as pd
import numpy as np
import json
import re
import sys

## To add:
## [hb89]0234+285 also known as BZQJ0237+2848, (ATEL12321)
#DES17E1ckd

def create_pattern_list():
    pattern_list_low  = []
    pattern_list_low += ["\\b(ngc) *?([0-9]{1,4})\\b", "\\b(m) *?([0-9]{1,3})\\b"]
    pattern_list_low += ["\\b(ugc) *?([0-9]{1,5})\\b"]

    pattern_list_low += ["\\b(icecube|grb|frb|pks|mrk|hawc|maxi|gw)([ -]?)([0-9\\.\\-\\+]{2,}[a-z]?)\\b"]
    pattern_list_low += ["\\b(ic)([ -]?)([0-9]{1,4})\\b"]
    pattern_list_low += ["\\b(ztf) *?([0-9]{2}[a-z]{7})\\b"]

    pattern_list_low += ["\\b(at|sn) *?([1-2]{1}[0-9]{3}[a-z]{1,4})\\b"]
    pattern_list_low += ["\\b(asas)([ -]?)(sn)([ -]?)([0-9]{2}[a-z]{2,3})\\b"]

    pattern_list_low += ["\\b(ps|gaia) *?([1-2]{1}[0-9]{1}[a-z]{1,4})\\b"]

    pattern_list_low += ["\\b(m31n) *?([0-9]{4})-([0-9]{2}[a-z]{1})\\b"]
    pattern_list_low += ["\\b(ptf|atlas) *?([0-9]{2}[a-z]{1,4})\\b"]

    
    pattern_list_low += ["\\b(4c) *?((\\+|-)[0-9]{2}\\.[0-9]{2}\\.[0-9]{1})\\b"]
    pattern_list_low += ["\\b(4c) *?((\\+|-)[0-9]{2}\\.[0-9]{2})\\b"]
    
    ### new from lm-astronomy
    pattern_list_low += ["\\b(lsq12) *?([a-z]{3})\\b"]
    pattern_list_low += ["\\b(des14) *?([a-z]{1}[0-9]{1})\\b"]
    
    pattern_list = []
    
    HH =  "(2[0-4]|[0-1][0-9])"
    MM =  "(90|[0-8][0-9])"
    MMm = "(90|[0-8][0-9])([0-9])"
    SS =  "(90|[0-8][0-9])"
    DD =  "(90|[0-8][0-9])"
    pDDd = "(\\+|-)(90|[0-8][0-9])([0-9])"

    LLL  = "([0-9][0-9][0-9])"
    BB   = "([0-9][0-9])"
    VVV  = "([0-9][0-9][0-9])"
    
    NAAA = "(([0-9][A-Z]{1,4})|([A-Z]{2,4}))"
    
    pattern_list += [f"\\b{NAAA} *?([0-9]{{6}})(?!-)\\b"]
    
    pattern_list += [f"\\b{NAAA} *?(J[0-9]{{6}}(\\+|-)[0-9]{{5}})(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?(J[0-9]{{6}}(\\.?)[0-9]{{1}}(\\+|-)[0-9]{{6}})(?!-)\\b"]

    pattern_list += [f"\\b{NAAA} *?(J[0-9]{{4}}(\\.?)[0-9]{{1}}(\\+|-)[0-9]{{4}})[a-z]{{0,1}}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{HH}{MM}(\\+|-){DD}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?(J?){HH}{MM}{pDDd}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?B{HH}{MM}(\\+|-){DD}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?B{HH}{MM}{pDDd}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?J{HH}{MM}(\\+|-){DD}{MM}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?J{HH}{MM}([0-9])(\\+|-){DD}{MM}(?!-)\\b"]
    
    pattern_list += [f"\\b{NAAA} *?{HH}{MMm}(\\+|-){DD}{MM}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{HH}{MM}(\\.?)([0-9])(\\+|-){DD}{MM}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{HH}{MM}{SS}(\\+|-){DD}{MM}{SS}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{HH}{MM}{SS}(\\.?)([0-9])(\\+|-){DD}{MM}{SS}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?B{HH}{MM}{SS}(\\.?)([0-9])(\\+|-){DD}{MM}{SS}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?J{HH}{MM}{SS}(\\.?)([0-9][0-9])(\\+|-){DD}{MM}{SS}(\\.?)([0-9])(?!-)\\b"]
    
    pattern_list += [f"\\b{NAAA} *?{LLL}(\\.?)([0-9])(\\+|-){BB}(\\.?)([0-9])(\\+|-){VVV}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?G{LLL}(\\.?)([0-9])(\\+|-){BB}(\\.?)([0-9])(\\+|-){VVV}(?!-)\\b"]
    
    FFF =   "([0-9][0-9][0-9])"
    FFFF =  "([0-9][0-9][0-9][0-9])"
    NNNN = FFFF
    NNNNN = "([0-9][0-9][0-9][0-9][0-9])"
    
    pattern_list += [f"\\b{NAAA} *?{FFF}-{NNNN}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{FFFF}-{NNNNN}(?!-)\\b"]
    
    YY = "[0-9][0-9]"
    MM = "[0-1][0-9]"
    DD = "[0-3][0-9]"
    pattern_list += [f"\\b{NAAA} *?{YY}{MM}{DD}A{{0,1}}(?!-)\\b"]
    
    return pattern_list, pattern_list_low

def rule_based_source_detector(file_atels, file_atel_sources, file_allunique_sources):
    pattern_list, pattern_list_low = create_pattern_list()
    
    df_atels   = pd.read_csv(file_atels)
    if "number" in df_atels.columns:
        df_atels.rename(columns={"number":"atelno"}, inplace=True)
    atels_ = df_atels["atelno"].values
    all_sources = []
    all_sources_low = []
    counter = 0
    for i, atel_ in enumerate(atels_):
        # atel_text = df_atels["Text processed"][df_atels["number"]==atel_].values[0].lower()
        atel_text = df_atels["body"][df_atels["atelno"]==atel_].values[0]

        atel_sources = []
        dict_data = {}

        for pattern in pattern_list_low:    
            for m in re.finditer(pattern, atel_text.lower()):
                source_ = m.group(0).replace(" ","")
                
                if "asas" in source_:
                    source_ = source_.replace("-", "")
                    source_ = source_.replace("sn", "sn-")

                atel_sources.append(source_)
                all_sources.append(source_)
                all_sources_low.append(source_.replace(" ","").lower())

        for pattern in pattern_list:    
            for m in re.finditer(pattern, atel_text):
                source_ = m.group(0)
                if source_.replace(" ","").lower() not in atel_sources:
                    atel_sources.append(source_)
                    all_sources.append(source_)
                    all_sources_low.append(source_.replace(" ","").lower())
                
        
        if len(atel_sources) != 0:
            atel_sources = list(set(atel_sources))
            # if "at2018xyz" in atel_sources:
            #     atel_sources.remove("at2018xyz")
            # if "asassn-18xx" in atel_sources:
            #     atel_sources.remove("asassn18xx")
            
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

        all_sources = list(set(all_sources))
        all_sources_low = list(set(all_sources_low))
        print(len(all_sources), len(all_sources_low))

        # if "at2018xyz" in all_sources:
        #     all_sources.remove("at2018xyz")
        # if "asassn-18xx" in all_sources:
        #     all_sources.remove("asassn18xx")

        print(len(all_sources))

        dict_tmp = {"Sources": all_sources}
        df_tmp = pd.DataFrame(dict_tmp)
        df_tmp.to_csv(file_allunique_sources, index=False)


if __name__ == "__main__":
    
    # file_atels   = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"
    file_atels             = sys.argv[1]
    # file_atel_sources      = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_SOURCES.csv"
    file_atel_sources      = sys.argv[2]
    # file_allunique_sources = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/list_all_unique_sources.csv"
    file_allunique_sources = sys.argv[3]
    rule_based_source_detector(file_atels, file_atel_sources, file_allunique_sources)
