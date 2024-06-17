import pandas as pd
import numpy as np
import json
import re
import sys

def create_dict():
    dict_t = {}
    dict_s = {}
    dict_o = {}
    dict_i = {}

    dict_t["AAT"]    = {"full": "Anglo-Australian Telescope", "name": "Anglo-Australian"}
    dict_t["TACTIC"] = {"full": "TeV Atmospheric Cherenkov Telescope with Imaging Camera", "name": None}
    dict_t["IACT"]   = {"full": "Imaging Atmospheric Cherenkov Telescope", "name": None} 
    dict_t["Tel1"]     = {"full": "Bok telescope", "name": "Bok"}
    dict_t["FGST"]   = {"full": "Fermi Gamma-ray Space Telescope", "name": "Fermi"}
    dict_t["Tel2"]     = {"full": "Shane telescope", "name": "Shane"}
    dict_t["Tel3"]     = {"full": "Hale telescope", "name": "Hale"}
    dict_t["Tel4"]     = {"full": "Keck I telescope", "name": "Keck I"}
    dict_t["REM"]    = {"full": "REM telescope", "name": None}
    dict_t["FACT"]   = {"full": "First G-APD Cherenkov Telescope", "name": None}
    dict_t["Tel5"]    = {"full": "Schmidt telescope", "name": "Schmidt"}
    dict_t["Tel6"]     = {"full": "Faulkes Telescope", "name": "Faulkes"}
    dict_t["Tel7"]     = {"full": "Copernico Telescope", "name": "Copernico"}
    dict_t["HST"]    = {"full": "Hubble Space Telescope", "name": "Hubble"}
    # dict_t["NOT"]    = {"full": "Nordic Optical Telescope", "name": None}
    dict_t["Tel8"]    = {"full": "SARA telescope", "name": "SARA"}
    dict_t["LAT"]    = {"full": "Large Area Telescope", "name": None}
    dict_t["MDM"]    = {"full": "MDM telescope", "name": None}
    dict_t["Tel9"]     = {"full": "Liverpool Telescope", "name": "Liverpool"}
    dict_t["JKT"]    = {"full": "Jacobus Kapteyn Telescope", "name": "Jacobus Kapteyn"}
    dict_t["CDK"]    = {"full": "CDK Cassegrain telescope", "name": None}
    dict_t["AGILE"]  = {"full": "AGILE Gamma-ray satellite", "name": None}
    dict_t["Tel10"]     = {"full": "Magellan Telescope", "name": "Magellan"}
    dict_t["Tel11"]     = {"full": "Baade telescope", "name":"Baade"}
    dict_t["Tel12"]    = {"full": "Brutus telescope", "name":"Brutus"}
    dict_t["Tel13"]    = {"full": "Leavitt telescope", "name":"Leavitt"}
    dict_t["PGT"]    = {"full": "Payne-Gaposchkin telescope", "name":"Payne-Gaposchkin"}
    dict_t["Tel14"]    = {"full": "Cassius telescope", "name":"Cassius"}
    dict_t["Tel15"]    = {"full": "Paczynski telescope", "name":"Paczynski"}
    dict_t["VLT"]    = {"full": "Very Large Telescope", "name": None}
    dict_t["UH88"]   = {"full": "University of Hawaii 88-inch telescope", "name": "University of Hawaii 88-inch"}
    dict_t["ENTT"]   = {"full": "ESO New Technology Telescope", "name":None}
    dict_t["VISTA"]  = {"full": "VISTA telescope", "name":None}
    dict_t["SALT"]   = {"full": "Southern African Large Telescope", "name":None}
    dict_t["RATAN"]  = {"full": "RATAN-600 radio telescope", "name":None}

    dict_s["NUTS"]   = {"full": "NOT Unbiased Transient Survey", "name": "Unbiased Transient Survey"}
    dict_s["DES"]    = {"full": "Dark Energy Survey", "name": None}
    dict_s["ASASSN"] = {"full": "All Sky Automated Survey for SuperNovae", "name": None} 
    dict_s["SCAT"]   = {"full": "Spectral Classification of Astronomical Transients survey", "name": "Spectral Classification of Astronomical Transients"} 
    dict_s["BTS"]   = {"full": "Bright Transient Survey", "name": None} 
    dict_s["PSST"] = {"full": "Pan-STARRS Survey for Transients", "name": None} 

    dict_i["RSS"] = {"full": "Robert Stobie Spectrograph", "name": None}

    dict_o["TO"]     = {"full":"Terskol Observatory", "name": "Terskol"}
    dict_o["LCO"]    = {"full":"Las Cumbres Observatory", "name": "Las Cumbres"}
    dict_o["HO"]     = {"full":"Haleakala Observatory", "name": "Haleakala"}
    dict_o["FLWO"]   = {"full":"F. L. Whipple Observatory", "name": "Whipple"}
    dict_o["GHO"]    = {"full": "Guillermo Haro Observatory", "name": "Guillermo Haro"}
    dict_o["OO"]     = {"full": "Ondrejov observatory", "name": "Ondrejov"}
    dict_o["FO"]     = {"full": "Foligno Observatory", "name": "Foligno"}
    dict_o["PO"]     = {"full": "Post Observatory", "name": "Post"}
    dict_o["NAOC"]   = {"full": "National Astronomical Observatories of China", "name":None}
    dict_o["LCO"]    = {"full": "Las Campinas Observatory", "name":"Las Campinas"}
    dict_o["ORM"]     = {"full": "Observatorio del Roque de los Muchachos", "name": None}
    dict_o["PaO"]     = {"full": "Palomar Observatory", "name": "Palomar"}
    dict_o["CXO"]     = {"full": "Chandra X-ray Observatory", "name":"Chandra"}

    return dict_s, dict_t, dict_o


def create_pattern_list():
    pattern_list = []
    pattern_list += ["\\b(pan)([ -]?)(starrs)([1,2]{0,1})\\b"]
    names = ["LJT".lower()]

    names += ["YFOSC".lower()]
    names += ["WFC3".lower()]
    names += ["GALEX, faint in WISE/W1/W2, and detectable in 2MASS".lower()]
    names += ["SuperNova Integral Field Spectrograph (SNIFS)".lower()]
    
    
    df_i = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/telescopes/patterns_telescopes_surveys.csv")
    print(df_i)
    return names# + list(df_i["Telescopes"].values)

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
        atel_text = np.array(df_atels["body"][df_atels["atelno"]==atel_].values[0].split(" "))
        
        tel_pos = np.argwhere(atel_text == "telescope")
        tel_pos1 = np.argwhere(atel_text == "Telescope")
        
        if len(tel_pos) > 1:
            # print(atel_text)
            # print(tel_pos, len(tel_pos))
            for p_ in tel_pos:
                if atel_text[p_[0]-1] == "radio" or atel_text[p_[0]-1] == "Radio":
                    tt_ = " ".join(list(atel_text[p_[0]-5: p_[0]+ 1]))
                    telescopes_.append(tt_)
        
        if len(tel_pos1) > 1:
            for p_ in tel_pos1:
                if atel_text[p_[0]-1] == "radio" or atel_text[p_[0]-1] == "Radio":
                    tt_ = " ".join(list(atel_text[p_[0]-3: p_[0]+ 4]))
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
    # file_atels             = sys.argv[1]
    file_atel_telescopes = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_ACRONYMS_2.csv"
    # file_atel_sources      = sys.argv[2]
    # file_allunique_sources = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/list_all_unique_sources.csv"
    # file_allunique_sources = sys.argv[3]
    rule_based_telescope_detector(file_atels, file_atel_telescopes)

