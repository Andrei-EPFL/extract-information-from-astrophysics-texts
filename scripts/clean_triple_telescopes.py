import pandas as pd
import numpy as np
import json
import re
import sys

from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import SKOS, DCTERMS, RDF, RDFS
EX = Namespace("http://example.org/")
g_label_site = len("http://www.w3.org/2000/01/rdf-schema#label")


                
def rule_based_telescope_detector(file_atels, file_atel_telescopes, output_):
    g = Graph()
    g.parse("../data/telescopes/telescope_observatory_survey.ttl", format="n3")
    
    df_atels   = pd.read_csv(file_atels)
    atels_ = df_atels["number"].values
    
    for s, p, label_telescope in g.triples((None, RDFS.label, "10m Mizusawa radio telescope")):
        print(s, p, label_telescope)
#     exists_df_save = 0
#     for i, atel_ in enumerate(atels_):
#         print(f"{i}/{len(atels_)}")
#         atel_text_upper = df_atels["Text processed"][df_atels["number"]==atel_].values[0]
#         atel_text = atel_text_upper.lower()
        
#         dict_telescope   = find_entity(g, EX.telescope, atel_text, atel_text_upper)
#         dict_survey      = find_entity(g, EX.survey, atel_text, atel_text_upper)
#         dict_observatory = find_entity(g, EX.observatory, atel_text, atel_text_upper)
#         # print(dict_telescope, dict_survey, dict_observatory)

#         atel_tso = []
#         type_key = []
#         for key in dict_telescope.keys():
#             list_key = dict_telescope[key] + dict_survey[key] + dict_observatory[key]
#             atel_tso += list_key
#             type_key += [key]*len(list_key)

#         dict_data = {"ATELNO": [atel_] * len(atel_tso), "Telescopes": atel_tso, "LabelType": type_key}
#         df_data = pd.DataFrame(dict_data)
#         df_data.drop_duplicates(subset=['Telescopes'], inplace=True)
        
#         if exists_df_save == 0:
#             df_save = df_data
#             exists_df_save = 1
#         else:
#             df_save = pd.concat([df_save, df_data], ignore_index=True)
    
#     df_save.to_csv(file_atel_telescopes)

if __name__ == "__main__":
    
    file_atels        = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"

    file_atel_telescopes = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_TELESCOPES_TRIPLE.csv"
    output_ = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_TELESCOPES_TRIPLE_CLEAN.csv"

    rule_based_telescope_detector(file_atels, file_atel_telescopes, output_)

