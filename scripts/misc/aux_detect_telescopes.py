import pandas as pd
import numpy as np
import json
import re
import sys

from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import SKOS, DCTERMS, RDF, RDFS
EX = Namespace("https://odahub.io/ontology#")
g_label_site = len("http://www.w3.org/2000/01/rdf-schema#label")


def telescope_word_detector(file_atels, outfile):

    df_atels   = pd.read_csv(file_atels)
    atels_ = df_atels["atelno"].values
    
    telescopes_ = []
    for i, atel_ in enumerate(atels_):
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

        ### ACRONYM FINDER
        # m = re.findall("\\b[A-Z]{5, 10}\\b", atel_text)
        # m = re.findall(f"\\b{acr}\\b", atel_text)
        # m = re.findall(f"\\b([a-z]{1,7})([ -]?)([a-z]{1,7})([ -]?)(telescope)\\b", atel_text)
   

    np.save(outfile, np.array(telescopes_))


def find_entity(g, class_, atel_text, atel_text_upper):
    dict_ = {"label":[], "altLabel":[], "hiddenLabel":[]}
    for i, [u_telescope, p, o] in enumerate(g.triples((None, RDF.type, class_))):
            
        exists_label_telescope = 0
        for s, p, label_telescope in g.triples((u_telescope, RDFS.label, None)):

            result = re.search("\\b(" + label_telescope.lower() + ")([1-2]{0,1})\\b", atel_text)
            if result:
                exists_label_telescope = 1
                val_ = result.group(0)
                add_ = val_[len(label_telescope):]
                dict_["label"].append(label_telescope)

        exists_altlabel_telescope = 0
        if exists_label_telescope == 0:
            for s, p, altlabel_telescope in g.triples((u_telescope, SKOS.altLabel, None)):

                result = re.search("\\b(" + altlabel_telescope + ")\\b", atel_text_upper)
                if result:
                    exists_altlabel_telescope = 1
                    val_ = result.group(0)
                    dict_["altLabel"].append(val_)

            if exists_altlabel_telescope == 0:
                for s, p, hiddenlabel_telescope in g.triples((u_telescope, SKOS.hiddenLabel, None)):

                    result = re.search("\\b" + hiddenlabel_telescope.lower() + "\\b", atel_text)
                    if result:
                        val_ = result.group(0)
                        dict_["hiddenLabel"].append(hiddenlabel_telescope)

    return dict_
                    
def detect_telescopes_not_in_ontology(list_):
    g = Graph()
    g.parse("/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/telescope_observatory_survey.ttl", format="n3")
    
    not_exist = []

    exists_df_save = 0
    for tel_ in set(list_):
        dict_observatory         = find_entity(g, EX.observatory,         tel_.lower(), tel_)
        dict_survey              = find_entity(g, EX.survey,              tel_.lower(), tel_)
        dict_misctelescope       = find_entity(g, EX.misctelescope,       tel_.lower(), tel_)
        dict_telescope           = find_entity(g, EX.telescope,           tel_.lower(), tel_)
        dict_telescopetype       = find_entity(g, EX.telescopetype,       tel_.lower(), tel_)
        dict_spacetelescope      = find_entity(g, EX.spacetelescope,      tel_.lower(), tel_)
        dict_refractingtelescope = find_entity(g, EX.refractingtelescope, tel_.lower(), tel_)
        dict_radiotelescope      = find_entity(g, EX.radiotelescope,      tel_.lower(), tel_)
        dict_institution         = find_entity(g, EX.institution,         tel_.lower(), tel_)
        dict_instrument          = find_entity(g, EX.instrument,          tel_.lower(), tel_)

        atel_tso = []
        type_key = []
        for key in dict_telescope.keys():
            list_key = dict_institution[key] + dict_spacetelescope[key] + dict_telescope[key] + dict_survey[key] + dict_observatory[key] + dict_radiotelescope[key] + dict_refractingtelescope[key] + dict_instrument[key] + dict_telescopetype[key] + dict_misctelescope[key]
            atel_tso += list_key
            type_key += [key]*len(list_key)

        if len(atel_tso) == 0:
            not_exist.append(tel_)

    return not_exist

def rule_based_telescope_detector(file_atels, file_atel_telescopes):
    
    df_atels   = pd.read_csv(file_atels)
    # atels_ = df_atels["number"].values
    atels_ = df_atels["telescope"]
    
    list_ = []
    # print(atels_)
    for t_ in atels_:
        list_ += t_.replace("[", "").replace("]","").replace("'","").split(", ")
    
    new= atels_[2].replace("[", "").replace("]","").replace("'","").split(", ")
    print(atels_[2], new, type(new))    
    print(set(list_), len(set(list_)))
    
    df_save = detect_telescopes(list_)
    
    df_save.to_csv(file_atel_telescopes)

if __name__ == "__main__":

    telescope_word_detector(file_atels):
    
    file_atels           = "../../data/astro_nlp_ner_name_entities.csv"
    file_atel_telescopes = "./test.csv"

    rule_based_telescope_detector(file_atels, file_atel_telescopes)

