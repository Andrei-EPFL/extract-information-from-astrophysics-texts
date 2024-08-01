import pandas as pd
import numpy as np
import json
import re
import sys

## To add:
## [hb89]0234+285 also known as BZQJ0237+2848, (ATEL12321)
#DES17E1ckd

def split_text_in_phrases(atel_, text_):
    list_proto_phrases= re.split(r"(\. [a-z])", text_)
    for i in range(1, len(list_proto_phrases) - 1, 2):
        back_  = list_proto_phrases[i][0]
        front_ = list_proto_phrases[i][-1]
        list_proto_phrases[i+1] = front_ + list_proto_phrases[i+1]
        list_proto_phrases[i-1] = list_proto_phrases[i-1] + back_

    list_phrases = []
    for i in range(0, len(list_proto_phrases), 2):
        list_phrases.append(list_proto_phrases[i])
    
    text_check = " ".join(list_phrases)    
    if text_check != text_:
        print(atel_)

    return list_phrases

def create_pattern_list():
    pattern_list_ra     = []
    pattern_list_dec    = []
    pattern_list_ra_dec = []
    pattern_list_table  = []
    ra_text  = "r(\\.|)a(\\.|\\:|)"
    dec_text = "dec(l|)(\\.|)"
    
    # pattern_list += [f"\({ra_text}\\b"]
    # pattern_list += [f"\({dec_}\\b"]
    # pattern_list += [f"\\b{ra_text}\\b"]
    # pattern_list += [f"\\b{dec_}\\b"]
    units_minutes = "(\\'|m|\\:|\\' |m |\\: |)"
    units_minutes_mix_all = "(\\'|m|\\:| )"
    units_seconds = '(\\"|s|\\:|\\" |s |\\: |)'
    units_seconds_mix_all = '(\\"|s|\\:| |)'
    
    degree_ = "((deg)|d|)"
    assignment_char = "(( |)(=|\\:)( |))"
    
    units_dec_min = "\\'m"
    units_dec_sec = '\\"s'
    units_dec_deg = "dego"
    ra_value  = f"([0-9\\.\\:\\s{units_dec_min}{units_dec_sec}hdeg]{{2,}})"
    dec_value = f"(\\+|-|)([0-9\\.\\:\\s{units_dec_min}{units_dec_sec}{units_dec_deg}]{{2,}})"    
    ra_value_deg    = "(\\d{1,3}(\\.|)\\d{0,})"
    dec_value_deg   = "(\\+|-|)(\\d{1,2}(\\.|)\\d{0,})"

    ra_dec = f"({ra_text},( |){dec_text})"

    ### GOOD
    pattern_list_ra  += [f"\\b({ra_text}{assignment_char}{ra_value})\\b"]
    pattern_list_dec += [f"\\b({dec_text}{assignment_char}{dec_value})\\b"]
        
    pattern_J2000 = "( |)(-|)((\((((j|)2000(.0|))|(deg))\))|(2000))"
    pattern_list_ra  += [f"({ra_text}{pattern_J2000}{assignment_char}{ra_value})"]
    pattern_list_dec += [f"({dec_text}{pattern_J2000}{assignment_char}{dec_value})"]

    

    ### TESTS
#     position_dotdot = "([0-9]{1,2}(\\:)[0-9]{1,2}(\\:|)[0-9]{0,2}(\\.|)[0-9]{0,})"
#     position_space  = "([0-9]{1,2}( )[0-9]{1,2}( )[0-9]{1,2}(\\.|)[0-9]{0,})"
    
#     ra_hms          = f"([0-9]{{1,2}}(h|h )[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}({units_seconds}|)(\\.|)[0-9]{{0,}}{units_seconds})"
#     dec_dms         = f"([0-9]{{1,2}}(d|(deg)|o|d |(deg) |o )[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}({units_seconds}|)(\\.|)[0-9]{{0,}}{units_seconds})"

#     ra_hms_mix_all  = f"([0-9]{{1,2}}(h|\\:| )[0-9]{{1,2}}{units_minutes_mix_all}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds_mix_all})"
#     dec_dms_mix_all = f"([0-9]{{1,2}}(d|(deg)|o|\\:| )[0-9]{{1,2}}{units_minutes_mix_all}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds_mix_all})"
    
#     # |({ra_value_deg}( |){degree_})
#     # |({dec_value_deg}( |){degree_})
#     pattern_list_ra  += [f"\\b{ra_text}{assignment_char}(({position_dotdot})|({ra_hms})|({position_space})|({ra_hms_mix_all}))( |)\\b"]
#     pattern_list_dec += [f"\\b{dec_text}{assignment_char}(\\+|-|)(({position_dotdot})|({dec_dms})|({position_space})|({dec_dms_mix_all}))( |)\\b"]

    # pattern_list_ra += [f"\\b({ra_text}{assignment_char}([0-9]{{1,2}}(h)[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds}))\\b"]
    # pattern_list_ra += [f"\\b({ra_text}{assignment_char}([0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\.|)[0-9]{{0,}}))\\b"]
    # pattern_list_ra += [f"\\b({ra_text}{assignment_char}([0-9]{{1,2}}( )[0-9]{{1,2}}( )[0-9]{{1,2}}(\\.|)[0-9]{{0,}}))\\b"]
    
    # pattern_list_dec += [f"\\b({dec_text}{assignment_char}(\\+|-|)([0-9]{{1,2}}(d|(deg))[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds}))\\b"]
    # pattern_list_dec += [f"\\b({dec_text}{assignment_char}(\\+|-|)([0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\.|)[0-9]{{0,}}))\\b"]
    # pattern_list_dec += [f"\\b({dec_text}{assignment_char}(\\+|-|)([0-9]{{1,2}}( )[0-9]{{1,2}}( )[0-9]{{1,2}}(\\.|)[0-9]{{0,}}))\\b"]
    
    

    ### TABLES
    pattern_list_table += [f"([0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\.|)[0-9]{{0,}})((( |)(,|\\|)( |))|( ))(\\+|-|)([0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\.|)[0-9]{{0,}})"]
    pattern_list_table += [f"([0-9]{{1,2}}( )[0-9]{{1,2}}( )[0-9]{{1,2}}(\\.|)[0-9]{{0,}})((( |)(,|\\|)( |))|( ))(\\+|-|)([0-9]{{1,2}}( )[0-9]{{1,2}}( )[0-9]{{1,2}}(\\.|)[0-9]{{0,}})"]
    pattern_list_table += [f"([0-9]{{1,2}}(h)[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds})((( |)(,|\\|)( |))|( ))(\\+|-|)([0-9]{{1,2}}(d|(deg))[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds})"]

    ### PAIRS
    pattern_list_ra_dec += [f"\(j2000 {ra_dec}\){assignment_char}\({ra_value_deg}( |)(,|)( |){dec_value_deg}\)( |){degree_}"]
    pattern_list_ra_dec += [f"\({ra_dec}( |)(j|)2000(.0|)\){assignment_char}(\(|){ra_value}( |)(,|)( |){dec_value}(\)|)"]
    pattern_list_ra_dec += [f"\({ra_dec} {ra_value}( |)(,)( |){dec_value}\)"]
    pattern_list_ra_dec += [f"({ra_text}( |)\((j|)2000(.0|)\) {ra_value}), ({dec_text}( |)\((j|)2000(.0|)\) {dec_value})"]

    pattern_list_ra_dec += [f"\\b({ra_text} {ra_value}(, | |; |,|;){dec_text} {dec_value})\\b"]
    pattern_list_ra_dec  += [f"\\b({ra_text}{assignment_char}{ra_value})( )({dec_text}{assignment_char}{dec_value})\\b"]
    
    pattern_list_ra_dec += [f"\\b{ra_dec}{assignment_char}{ra_value}( |)(,|)( |){dec_value}\\b"]
    pattern_list_ra_dec += [f"\({ra_dec}\){assignment_char}(\(|){ra_value}( |)(,|)( |){dec_value}(\)|)"]

    pattern_list_ra_dec += [f"({ra_text}(\\/|,|, ){dec_text}( |)(\((j|)2000(.0|)\)|){assignment_char}{ra_value}( |,|, ){dec_value})"]
    
    pattern_list_ra_dec += [f"({ra_text}( and ){dec_text} {ra_value}( and ){dec_value})"]
    
    
    ##MISC
    ###too general
    # pattern_list += ["\\b((\\d{1,3}(\\.)\\d{2,})( )(\\+|-)(\\d{1,2}(\\.)\\d{2,}))\\b"]    
    
    # l, b
    # pattern_list += ["\\b(l,[ ]{0,}b[ ]{0,}=[ ]{0,}(\\d{1,3}\\.\\d{1,})[ ]{0,}(deg)(,|)[ ]{0,}(\\+|-|)(\\d{1,2}\\.\\d{1,})[ ]{0,}(deg))\\b"]
    # pattern_list += ["\((l,[ ]{0,}b\)[ ]{0,}=[ ]{0,}\((\\d{1,3}\\.\\d{1,})[ ]{0,}(deg)(,|)[ ]{0,}(\\+|-|)(\\d{1,2}\\.\\d{1,})[ ]{0,}(deg))\)"]
    
    
    ### Older:
    # pattern_list_ra  += [f"\\b({ra_text}{assignment_char}{ra_value} *?{degree_})\\b"]
    # pattern_list_dec += [f"\\b({dec_text}{assignment_char}{dec_value} *?{degree_})\\b"]
    # pattern_list_ra  += [f"\\b({ra_text}-2000{assignment_char}{ra_value})\\b"]
    # pattern_list_dec += [f"\\b({dec_text}-2000{assignment_char}{dec_value})\\b"]
    ### Dec-2000: +20deg 00' 24.7''
    
    #RA, Dec = 267.410 deg, -28.358 deg, J2000
    #RA,Dec = 03:33:18.8 +37:18:11 (J2000) 
    # R.A., Dec. = 274.605, -24.542 deg (J2000
    #ra, dec = 01 36 18 +66 10 36 (J2000)
    
    #RA,Dec(2000): 114.52 (+2.82d -2.50d); +15.56(+1.81 -1.39)  ATel #15098
    return pattern_list_ra_dec, pattern_list_ra, pattern_list_dec, pattern_list_table


#CFHT-COVET (Coma and Virgo Exploration for Transients)  COVET-090218A|

def rule_based_ra_dec_detector(file_atels, file_atel_sources):
    pattern_list_ra_dec, pattern_list_ra, pattern_list_dec, pattern_list_table = create_pattern_list()

    df_atels   = pd.read_csv(file_atels)
    atels_ = df_atels["atelno"].values
    all_ra_dec = []
    counter = 0
    for i, atel_ in enumerate(atels_):
        atel_text = df_atels["body"][df_atels["atelno"]==atel_].values[0]
        atel_text = " ".join(atel_text.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")
        
        dict_data = {}

        start_list = []
        end_list = []
        span_list = []
        atel_ra_dec = []
        for pattern_ in pattern_list_ra_dec + pattern_list_table: # 
            for m in re.finditer(pattern_, atel_text.lower()):
                pos_ = m.group(0)#.replace(" ",":").replace(":=:", "=").replace(":=", "=").replace("=:", "=")
                all_ra_dec.append(pos_)
                atel_ra_dec.append(pos_)
                start, end = m.span()
                span = atel_text[start: end]
                start_list.append(start)
                end_list.append(end)
                span_list.append(span)
                
        atel_ra = []
        atel_dec = []

        # if len(atel_ra_dec) == 0:
        for pattern_ in pattern_list_ra:
            for m in re.finditer(pattern_, atel_text.lower()):
                pos_ = m.group(0)#.replace(" ",":").replace(":=:", "=").replace(":=", "=").replace("=:", "=")
                atel_ra.append(pos_)
                all_ra_dec.append(pos_)
                start, end = m.span()
                span = atel_text[start: end]
                start_list.append(start)
                end_list.append(end)
                span_list.append(span)

        for pattern_ in pattern_list_dec:
            for m in re.finditer(pattern_, atel_text.lower()):
                pos_ = m.group(0)#.replace(" ",":").replace(":=:", "=").replace(":=", "=").replace("=:", "=")
                atel_dec.append(pos_)
                all_ra_dec.append(pos_)
                start, end = m.span()
                span = atel_text[start: end]
                start_list.append(start)
                end_list.append(end)
                span_list.append(span)

        if len(atel_ra) != len(atel_dec):
            print(atel_, len(atel_ra_dec), len(atel_ra), len(atel_dec))
        
        ra_dec_data = atel_ra_dec + atel_ra + atel_dec
        dict_data = {"ATELNO": [atel_] * len(ra_dec_data), "Sources": ra_dec_data, "Start": start_list, "End": end_list, "Value": span_list}
        
                
    
        if len(ra_dec_data) != 0:
            df_data = pd.DataFrame(dict_data)

            if counter == 0:
                df_save = df_data
                counter += 1
            else:
                df_save = pd.concat([df_save, df_data], ignore_index=True)
                counter += 1

    if len(all_ra_dec) != 0:
        df_save.to_csv(file_atel_sources, index=False)

    print(len(all_ra_dec))
    

def rule_based_ra_dec_detector_phrase(file_atels, file_atel_sources):
    pattern_list_ra_dec, pattern_list_ra, pattern_list_dec, pattern_list_table = create_pattern_list()

    df_atels   = pd.read_csv(file_atels)
    atels_ = df_atels["atelno"].values
    all_ra_dec = []
    counter = 0
    for i, atel_ in enumerate(atels_):
        atel_text = df_atels["body"][df_atels["atelno"]==atel_].values[0]
        atel_text = " ".join(atel_text.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")
        list_phrases = split_text_in_phrases(atel_, atel_text.lower())
        
        for phrase_ in list_phrases:
            dict_data = {}

            start_list = []
            end_list = []
            span_list = []
            atel_ra_dec = []
            for pattern_ in pattern_list_ra_dec + pattern_list_ra + pattern_list_dec + pattern_list_table: # 
                for m in re.finditer(pattern_, phrase_.lower()):
                    pos_ = m.group(0)#.replace(" ",":").replace(":=:", "=").replace(":=", "=").replace("=:", "=")
                    all_ra_dec.append(pos_)
                    atel_ra_dec.append(pos_)
                    start, end = m.span()
                    span = phrase_[start: end]
                    start_list.append(start)
                    end_list.append(end)
                    span_list.append(span)



            dict_data = {"ATELNO": [atel_] * len(atel_ra_dec), "Sources": atel_ra_dec, "Start": start_list, "End": end_list, "Value": span_list, "Text": phrase_}



            if len(atel_ra_dec) != 0:
                df_data = pd.DataFrame(dict_data)

                if counter == 0:
                    df_save = df_data
                    counter += 1
                else:
                    df_save = pd.concat([df_save, df_data], ignore_index=True)
                    counter += 1

    if len(all_ra_dec) != 0:
        df_save.to_csv(file_atel_sources, index=False)

    print(len(all_ra_dec))

def clean_catalogue(file_atels, file_atel_sources, clean_output):
    df = pd.read_csv(file_atel_sources)
    df_atels = pd.read_csv(file_atels)
    atels, c = np.unique(df["ATELNO"].values, return_counts=True)
    df.drop_duplicates(inplace=True)

    for a_n, atel_ in enumerate(atels):
        dict_data = {"Value": [], "ATELNO": [], "Start": [], "End": []}
        text_ = df_atels["body"][df_atels["atelno"]==atel_].values[0]
        text_ = " ".join(text_.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")
        df_tmp1 = df[df["ATELNO"] == atel_]
        df_tmp0 = df_tmp1.drop(["Sources"], axis=1)
        if len(df_tmp0) > 1:
            df_tmp = df_tmp0.sort_values("Start")
            start_ = df_tmp["Start"].values
            end_ = df_tmp["End"].values
            # print(df_tmp)
            for i in range(1, len(start_)):
                if start_[i] <= end_[i-1]:
                    # print(atel_)
                    start_[i] = start_[i-1]
                    max_ = max(end_[i-1], end_[i])
                    end_[i-1], end_[i] = max_, max_
                    end_[i-1] = -1
                    start_[i-1] = -1

            for s_i, e_i in zip(start_, end_):
                if s_i != -1:
                    dict_data["ATELNO"]   += [atel_]
                    dict_data["Start"]    += [s_i]
                    dict_data["End"]      += [e_i]
                    dict_data["Value"] += [text_[s_i: e_i]]
                    # print(dict_data)
            df_data = pd.DataFrame(dict_data)
            df_data.drop_duplicates(inplace=True)
            # df_data.dropna(inplace=True)        
        else:
            df_data = df_tmp0



        if a_n == 0:
            df_save = df_data
        else:
            df_save = pd.concat([df_save, df_data], ignore_index=True)

    # df_save = df_save[df_save.Start != -1]

    df_save.to_csv(clean_output, index=False)
    
def clean_catalogue_phrase(file_atels, file_atel_sources, clean_output):
    df = pd.read_csv(file_atel_sources)
    df_atels = pd.read_csv(file_atels)
    atels, c = np.unique(df["ATELNO"].values, return_counts=True)
    df.drop_duplicates(inplace=True)

    for a_n, atel_ in enumerate(atels):
        
        df_tmp2 = df[df["ATELNO"] == atel_]
        df_tmp1 = df_tmp2.drop(["Sources"], axis=1)
        phrases_, c = np.unique(df_tmp1["Text"].values, return_counts=True)
        for p_n, phrase_ in enumerate(phrases_):
            df_tmp0 = df_tmp1[df_tmp1["Text"] == phrase_]
            if len(df_tmp0) > 1:
                dict_data = {"Value": [], "ATELNO": [], "Start": [], "End": [], "Text":[]}
                df_tmp = df_tmp0.sort_values("Start")
                start_ = df_tmp["Start"].values
                end_   = df_tmp["End"].values
                for i in range(1, len(start_)):
                    if start_[i] <= end_[i-1]:
#                     # print(atel_)
                        start_[i] = start_[i-1]
                        max_ = max(end_[i-1], end_[i])
                        end_[i-1], end_[i] = max_, max_
                        end_[i-1] = -1
                        start_[i-1] = -1

                for s_i, e_i in zip(start_, end_):
                    if s_i != -1:
                        dict_data["ATELNO"]   += [atel_]
                        dict_data["Start"]    += [s_i]
                        dict_data["End"]      += [e_i]
                        dict_data["Value"]    += [phrase_[s_i: e_i]]
                        dict_data["Text"]    += [phrase_]
                        # print(dict_data)
                df_data = pd.DataFrame(dict_data)
                df_data.drop_duplicates(inplace=True)
                # df_data.dropna(inplace=True)        
                # print(df_data)
        
            else:
                df_data = df_tmp0
            
            # print(df_tmp0)

            if a_n == 0 and p_n == 0:
                df_save = df_data
            else:
                df_save = pd.concat([df_save, df_data], ignore_index=True)

    df_save = df_save[df_save.Start != -1]
    df_save.to_csv(clean_output, index=False)
    
if __name__ == "__main__":
    
    file_atels   = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"
    
    # file_atel_sources      = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_RA_DEC_POSITIONS.csv"
    # clean_output = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_RA_DEC_POSITIONS_CLEAN.csv"
    # rule_based_ra_dec_detector(file_atels, file_atel_sources)
    # clean_catalogue(file_atels, file_atel_sources, clean_output)
    
    file_atel_sources      = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_RA_DEC_PHRASE_POSITIONS.csv"
    clean_output = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_RA_DEC_PHRASE_POSITIONS_CLEAN.csv"
    # rule_based_ra_dec_detector_phrase(file_atels, file_atel_sources)
    clean_catalogue_phrase(file_atels, file_atel_sources, clean_output)
