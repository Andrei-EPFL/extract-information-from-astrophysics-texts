import pandas as pd
import numpy as np
import json
import re
import sys

from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import SKOS, DCTERMS, RDF, RDFS
ODA = Namespace("https://odahub.io/ontology#")
g_label_site = len("http://www.w3.org/2000/01/rdf-schema#label")


def find_entity(g, class_, atel_text, atel_text_upper):
    dict_ = {"label":[], "altLabel":[], "hiddenLabel":[]}
    for i, [u_telescope, p, o] in enumerate(g.triples((None, RDF.type, class_))):
            
        exists_label_telescope = 0
        for s, p, label_telescope in g.triples((u_telescope, RDFS.label, None)):

            result = re.search("\\b(" + label_telescope.lower() + ")\\b", atel_text)
            if result:
                exists_label_telescope = 1
                # val_ = result.group(0)
                # add_ = val_[len(label_telescope):]
                dict_["label"].append(label_telescope)

        exists_altlabel_telescope = 0
        if exists_label_telescope == 0:
            for s, p, altlabel_telescope in g.triples((u_telescope, SKOS.altLabel, None)):

                result = re.search("\\b(" + altlabel_telescope + ")\\b", atel_text_upper)
                if result:
                    exists_altlabel_telescope = 1
                    # val_ = result.group(0)
                    dict_["altLabel"].append(altlabel_telescope)

            if exists_altlabel_telescope == 0:
                for s, p, hiddenlabel_telescope in g.triples((u_telescope, SKOS.hiddenLabel, None)):

                    result = re.search("\\b" + hiddenlabel_telescope.lower() + "\\b", atel_text)
                    if result:
                        # val_ = result.group(0)
                        dict_["hiddenLabel"].append(hiddenlabel_telescope)

    return dict_
                
def rule_based_telescope_detector(file_atels, file_atel_telescopes):
    g = Graph()
    g.parse("/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/telescope_observatory_survey.ttl", format="n3")
    
    df_atels   = pd.read_csv(file_atels)
    
    if "number" in df_atels.columns:
        df_atels.rename(columns={"number":"atelno"}, inplace=True)
    atels_ = df_atels["atelno"].values
    
    exists_df_save = 0
    for i, atel_ in enumerate(atels_):
        if i%100 == 0:
            print(i,"/", len(atels_))
        atel_text_upper = df_atels["body"][df_atels["atelno"]==atel_].values[0]
        atel_text = atel_text_upper.lower()
        
        dict_observatory         = find_entity(g, ODA.observatory,         atel_text, atel_text_upper)
        dict_survey              = find_entity(g, ODA.survey,              atel_text, atel_text_upper)
        dict_telescope           = find_entity(g, ODA.telescope,           atel_text, atel_text_upper)
        dict_misctelescope       = find_entity(g, ODA.misctelescope,       atel_text, atel_text_upper)
        dict_telescopetype       = find_entity(g, ODA.telescopetype,       atel_text, atel_text_upper)
        
        dict_spacetelescope      = find_entity(g, ODA.spacetelescope,      atel_text, atel_text_upper)
        dict_instrument          = find_entity(g, ODA.instrument,          atel_text, atel_text_upper)
        dict_institution         = find_entity(g, ODA.institution,         atel_text, atel_text_upper)
        dict_radiotelescope      = find_entity(g, ODA.radiotelescope,      atel_text, atel_text_upper)
        dict_refractingtelescope = find_entity(g, ODA.refractingtelescope, atel_text, atel_text_upper)
        
        result = re.search("\\bradio telescope\\b",   atel_text)
        if result:
            dict_radiotelescope["label"].append("radio telescope")
        else:
            result = re.search("\\bradio observatory\\b", atel_text)
            if result:
                dict_radiotelescope["label"].append("radio observatory")

        atel_tso = []
        type_key = []
        for key in dict_telescope.keys():
            list_key = dict_institution[key] + dict_spacetelescope[key] + dict_telescope[key] + dict_survey[key] + dict_observatory[key] + dict_radiotelescope[key] + dict_refractingtelescope[key] + dict_instrument[key] + dict_telescopetype[key] + dict_misctelescope[key]
            atel_tso += list_key
            type_key += [key]*len(list_key)

        dict_data = {"ATELNO": [atel_] * len(atel_tso), "Telescopes": atel_tso, "LabelType": type_key}
        df_data = pd.DataFrame(dict_data)
        df_data.drop_duplicates(subset=['Telescopes'], inplace=True)
        
        if exists_df_save == 0:
            df_save = df_data
            exists_df_save = 1
        else:
            df_save = pd.concat([df_save, df_data], ignore_index=True)
    
    df_save.to_csv(file_atel_telescopes)

if __name__ == "__main__":
    
    file_atels           = sys.argv[1]
    file_atel_telescopes = sys.argv[2]

    rule_based_telescope_detector(file_atels, file_atel_telescopes)

