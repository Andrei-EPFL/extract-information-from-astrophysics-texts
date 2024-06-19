import pandas as pd
import numpy as np
import json
import re
import sys

def create_dict():

    dict_t["IACT"]   = {"full": "Imaging Atmospheric Cherenkov Telescope", "name": None} 

    dict_o["TO"]     = {"full":"Terskol Observatory", "name": "Terskol"}
    dict_o["HO"]     = {"full":"Haleakala Observatory", "name": "Haleakala"}
    dict_o["FO"]     = {"full": "Foligno Observatory", "name": "Foligno"}
    dict_o["PO"]     = {"full": "Post Observatory", "name": "Post"}
    dict_o["LCO"]    = {"full": "Las Campinas Observatory", "name":"Las Campinas"}

    return dict_s, dict_t, dict_o



def rule_based_telescope_detector(file_atels, file_atel_sources):
    # dict_s, dict_t, dict_o = create_dict()

    df_atels   = pd.read_csv(file_atels)
    atels_ = df_atels["atelno"].values
    
    
    atel_tso = []
    
    # for acr in ['AGL', 'ANU', 'APO', 'ART', 'ASM', 'AXP', 'AZT', 'BTS', 'BVR', \
    #    'BZB', 'BZQ', 'CDS', 'COO', 'CSM', 'CTA', 'DIS', 'EEV', 'EXO',\
    #    'FLI', 'FTP', 'GIT', 'GPS', 'GPU', 'GRS', 'GTC', 'HBL', 'HCT',\
    #    'HET', 'HHO', 'HII', 'HJD', 'HLX', 'HRS', 'HSC', 'IFU', 'IGR',\
    #    'IIA', 'IIP', 'ING', 'ISM', 'JEM', 'JSI', 'KAF', 'KUG', 'LJT',\
    #    'LPV', 'MCG', 'MLO', 'MLS', 'MMT', 'MPC', 'MSU', 'MWC', 'NAO',\
    #    'NED', 'NEO', 'NET', 'NII', 'NOV', 'NRC', 'NSF', 'NSW', 'NUV',\
    #    'NYU', 'OAB', 'OII', 'OKC', 'OMC', 'OND', 'OSU', 'PCA', 'PCU',\
    #    'PDS', 'PGC', 'PHA', 'PSF', 'PSN', 'PSR', 'QPO', 'RAS', 'RCC',\
    #    'REU', 'RGB', 'RGS', 'RSS', 'SAI', 'SAO', 'SAX', 'SED', 'SGR',\
    #    'SII', 'SLX', 'SMA', 'SMC', 'SNR', 'SPI', 'SPT', 'SRT', 'SSC',\
    #    'SSS', 'STL', 'SXP', 'SXT', 'TCP', 'TDB', 'TDE', 'TJO', 'TMO',\
    #    'TNG', 'TOO', 'TXS', 'UBV', 'UGC', 'ULX', 'USA', 'VHE', 'VII',\
    #    'VSX', 'VVV', 'WFC', 'WIS', 'WIT', 'XRB', 'YSO']:
    telescopes_ = []
    for i, atel_ in enumerate(atels_):
        # atel_text = df_atels["Text processed"][df_atels["number"]==atel_].values[0].lower()
        atel_text_u = np.array(df_atels["body"][df_atels["atelno"]==atel_].values[0].split(" "))
        atel_text = np.array(df_atels["body"][df_atels["atelno"]==atel_].values[0].lower().split(" "))
        
        tel_pos = np.argwhere(atel_text == "telescope")
        
        if len(tel_pos) > 1:
            # print(atel_text)
            # print(tel_pos, len(tel_pos))
            for p_ in tel_pos:
                # if atel_text[p_[0]-1] == "radio":
                tt_ = " ".join(list(atel_text_u[p_[0]-5: p_[0]+ 5]))
                telescopes_.append(tt_)

    
        if i%2000 == 0:
            print(i)
        
        # m = re.findall("\\b[A-Z]{5, 10}\\b", atel_text)
        # m = re.findall(f"\\b{acr}\\b", atel_text)
        # m = re.findall(f"\\b([a-z]{1,7})([ -]?)([a-z]{1,7})([ -]?)(telescope)\\b", atel_text)
   
        # m = re.findall("\\b(DFB)\\b", atel_text)
        # atel_tso += list(m)
        # if len(list(m)) != 0:
            # print(atel_, m)
            # break
            # if(len(list(m))):
            #     print(atel_)
    #             if dict_t[key]["name"] and exists_full == 0:
    #                 for m in re.finditer("\\b" + dict_t[key]["name"].lower() + "\\b", atel_text):
    #                     source_ = m.group(0)#.replace(" ","")
    #                     atel_tso.append(source_)
    #                     exists_name = 1

    #             if exists_full == 0 and exists_name == 0:
    #                 for m in re.finditer("\\b" + key.lower() + "\\b", atel_text):
    #                     source_ = m.group(0)#.replace(" ","")
    #                     atel_tso.append(source_)



    #         if len(atel_tso) != 0:
    #             atel_tso = list(set(atel_tso))

    #             dict_data = {"ATELNO": [atel_] * len(atel_tso), "Telescopes": atel_tso}
    #             df_data = pd.DataFrame(dict_data)

    #             if exists_df_save == 0:
    #                 df_save = df_data
    #                 exists_df_save = 1
    #             else:
    #                 df_save = pd.concat([df_save, df_data], ignore_index=True)

    #     df_save.to_csv(file_atel_sources)
    # print(len(list(set(atel_tso))), list(set(atel_tso)))
    # print(np.unique(np.array(atel_tso), return_counts=True))
    # np.save("ACRONYM_5-10.dat", np.array(atel_tso))
    np.save("Telescopes_test.dat", np.array(telescopes_))
    
if __name__ == "__main__":
    
    file_atels        = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"
    file_atel_telescopes = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_ACRONYMS_2.csv"
    rule_based_telescope_detector(file_atels, file_atel_telescopes)

