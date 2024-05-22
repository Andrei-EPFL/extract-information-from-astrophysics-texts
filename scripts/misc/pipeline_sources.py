import pandas as pd
import numpy as np
import json
import re
import sys


def create_patter_list():
    pattern_list = []
    pattern_list += ["\\b(ngc) *?([0-9]{1,4})\\b", "\\b(m) *?([0-9]{1,3})\\b"]
    pattern_list += ["\\b(icecube|grb|frb|pks|mrk|hawc|maxi|gw)([ -]?)([0-9\\.\\-\\+]{2,}[a-z]?)\\b"]
    pattern_list += ["\\b(ic)([ -]?)([0-9]{1,4})\\b"]
    pattern_list += ["\\b(at|sn) *?([1-2]{1}[0-9]{3}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(ztf) *?([0-9]{2}[a-z]{7})\\b"]
    pattern_list += ["\\b(atlas)([0-9]{2}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(at|sn) *?([1-2]{1}[0-9]{3}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(gaia) *?([1-2]{1}[0-9]{1}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(ps) *?([1-2]{1}[0-9]{1}[a-z]{1,4})\\b"]
    pattern_list += ["\\b(pnv) *?(j[0-9]{8}\\+[0-9]{7})\\b"]
    pattern_list += ["\\b(ugc) *?([0-9]{1,5})\\b"]
    pattern_list += ["\\b(maxi) *?(j[0-9]{4}\\+[0-9]{3})\\b"]
    pattern_list += ["\\b(asas)([ -]?)(sn)([ -]?)([0-9]{2}[a-z]{2,3})\\b"]

    pattern_list += ["\\b(tcp) *?(j[0-9]{8}\\+[0-9]{7})\\b"]
    pattern_list += ["\\b(m31n) *?([0-9]{4})-([0-9]{2}[a-z]{1})\\b"]
    pattern_list += ["\\b(ptf) *?([0-9]{2}[a-z]{1,4})\\b"]

    pattern_list += ["\\b(rx) *?(j[0-9]{4}\\.[0-9]{1}\\+[0-9]{4})\\b"]
    pattern_list += ["\\b(rx) *?(j[0-9]{6}\\+[0-9]{5})\\b"]
    pattern_list += ["\\b(rx) *?(j[0-9]{6}\\.[0-9]{1}\\+[0-9]{6})\\b"]
    
    pattern_list += ["\\b(4c) *?(\\+[0-9]{2}\\.[0-9]{2}\\.[0-9]{1})\\b", "\\b(4c) *?(\\+[0-9]{2}\\.[0-9]{2})\\b"]
    pattern_list += ["\\b([0-4]{1}fgl) *?(j[0-9]{4}\\.[0-9]{1}\\+[0-9]{4})\\b"]
    pattern_list += ["\\b([0-4]{1}fgl) *?(j[0-9]{4}\\.[0-9]{1}\\+[0-9]{4})[a-z]{1}\\b"]
    pattern_list += ["\\b(2mass) *?(j[0-9]{6}\\.[0-9]{2}\\+[0-9]{6}\\.[0-9])\\b", "\\b(2mass) *?(j[0-9]{8}\\+[0-9]{7})\\b"]
    pattern_list += ["\\b(2mass) *?(j[0-9]{6}\\.[0-9]{2}\\-[0-9]{6}\\.[0-9])\\b", "\\b(2mass) *?(j[0-9]{8}\\-[0-9]{7})\\b"]
    pattern_list += ["\\b(leda) *?([0-9]{6})\\b"]
    
    return pattern_list

def rule_based_source_detector(pattern_list, atel_, atel_text, file_atel_sources):
    counter = 0
    scores_ = ["SearchScore", "LevenshteinScore", "GraphScore", "OntologyLocalScore", "OntologyGlobalScore", "KeywordsScore", "MixedScore"]

    atel_sources = []
    dict_data = {}

    for pattern in pattern_list:    
        for m in re.finditer(pattern, atel_text):
            source_ = m.group(0).replace(" ","")

            if "asas" in source_:
                source_ = source_.replace("-", "")
                source_ = source_.replace("sn", "sn-")

            atel_sources.append(source_)

    if len(atel_sources) != 0:
        atel_sources = list(set(atel_sources))
        if "at2018xyz" in atel_sources:
            atel_sources.remove("at2018xyz")
        if "asassn18xx" in atel_sources:
            atel_sources.remove("asassn18xx")

        if len(atel_sources) != 0:
            # check for the sources in the simbad or tns dictionary
            # if the source is not in any of the dictionary, update the simbad or tns dictionary
            # 
            
            
            dict_data = {"ATELNO": [atel_] * len(atel_sources), "PageTitle": atel_sources}
            for score_ in scores_:
                dict_data[score_] = [1] * len(dict_data["ATELNO"])

            dict_data["PageIDCounts"] = [-1] * len(dict_data["ATELNO"])

            df_save = pd.DataFrame(dict_data)
            df_save.to_csv(file_atel_sources)


if __name__ == "__main__":
    pattern_list = create_patter_list()
    
    # atel_text = "Przemyslaw R. Wozniak reports for OGLE team: An attempt to observe optical transient of GRB981226 was made in BeppoSAX 6' radius region reported by Di Ciolo et al. (IAUCirc 7074). On three nights following the announcement, Dec 27-29, approximately between 1:15 and 2:30 UT I collected 10 and 15-minute frames in I band, with the 1.3 m Warsaw University Observatory Telescope on Las Campanas. This amounted to 70,70,80 minutes of integration each night at 1.4, 1.3 and 1.2 seeing respectively. On the first night a faint object at R.A. = 23h29m27s.3, Decl. = -23d56'54 (J2000) with approximate magnitude I = 20.3 showed some evidence for decline of the flux. Two following nights did not confirm variability. It is most likely a faint galaxy close to detection limit on single exposures. I also looked at object reported by Castro-Tirado et al. (GCN 173) at R.A. = 23 29 35.0, Dec = -23 55 42 (J2000). On averages of frames from each night I can barely discern the object at estimated I = 21.4, close to detection limit, however I don't see evidence for variability in my data."
    # atel_ = "ATEL #38"
    
    atel_text = "Avishay Gal-Yam reports the following spectroscopic observations of supernovae by the CCCP, all obtained with the DBSP spectrograph mounted on the 200 Hale telescope at Palomar Observatory: A spectrum of SN 2005E (Graham & Li, IAUC  8465 ) indicates a type Ib, consistent with the identification by Foley & Filippenko (same IAUC). A spectrum of SN 2004gz (Puckett & Cox, IAUC  8460 ) indicates it is probably of type Ia, a few weeks after maximum light. A spectrum of SN 2005B (Lane, Gray  Boles, IAUC  8462 ) indicates it is a young type II SN, with blue continuum and lines of Halpha and Hbeta. A spectrum of the SN candidate in IC983 circulated by Li confirms it is indeed a SN of type II, with red continuum and well evolved lines of Halpha and IR Ca triplet, suggesting it is probably quite old. Finally, we wish to clarify that the observations reported in our previous telegram (ATEL 391) were of SN 2004gw, and not SN 1994gw, and thank H. Yamaoka for alerting us to our error. "
    atel_ = "ATEL #392"
    
    file_atel_sources = "test_sources.csv"

    
    rule_based_source_detector(pattern_list, atel_, atel_text.lower(), file_atel_sources)

