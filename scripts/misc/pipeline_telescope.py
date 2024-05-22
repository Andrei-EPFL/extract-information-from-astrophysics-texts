import pandas as pd
import numpy as np
import json
import re
import sys

from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import SKOS, DCTERMS, RDF, RDFS

from aux_functions import list_tel, compute_sensitivity, compute_sensitivity_int

EX = Namespace("https://odahub.io/ontology#")
g_label_site = len("http://www.w3.org/2000/01/rdf-schema#label")



def find_entity(g, class_, atel_text, atel_text_upper):
    dict_ = {"label":{"val": [], "URI": [], "Sensitivity": []}, "altLabel":{"val": [], "URI": [], "Sensitivity": []}, "hiddenLabel":{"val": [], "URI": [], "Sensitivity": []}}
    for i, [u_telescope, p, o] in enumerate(g.triples((None, RDF.type, class_))):
            
        exists_label_telescope = 0
        for s, p, label_telescope in g.triples((u_telescope, RDFS.label, None)):

            result = re.search("\\b(" + label_telescope.lower() + ")([1-2]{0,1})\\b", atel_text)
            if result:
                exists_label_telescope = 1
                val_ = result.group(0)
                add_ = val_[len(label_telescope):]
                dict_["label"]["val"].append(label_telescope)
                dict_["label"]["URI"].append(u_telescope)
                dict_["label"]["Sensitivity"].append(compute_sensitivity(list_tel(u_telescope, g)))

        exists_altlabel_telescope = 0
        if exists_label_telescope == 0:
            for s, p, altlabel_telescope in g.triples((u_telescope, SKOS.altLabel, None)):

                result = re.search("\\b(" + altlabel_telescope + ")\\b", atel_text_upper)
                if result:
                    exists_altlabel_telescope = 1
                    val_ = result.group(0)
                    dict_["altLabel"]["val"].append(val_)
                    dict_["altLabel"]["URI"].append(u_telescope)
                    dict_["altLabel"]["Sensitivity"].append(compute_sensitivity(list_tel(u_telescope, g)))

            if exists_altlabel_telescope == 0:
                for s, p, hiddenlabel_telescope in g.triples((u_telescope, SKOS.hiddenLabel, None)):

                    result = re.search("\\b" + hiddenlabel_telescope.lower() + "\\b", atel_text)
                    if result:
                        val_ = result.group(0)
                        dict_["hiddenLabel"]["val"].append(hiddenlabel_telescope)
                        dict_["hiddenLabel"]["URI"].append(u_telescope)
                        dict_["hiddenLabel"]["Sensitivity"].append(compute_sensitivity(list_tel(u_telescope, g)))
                
    return dict_


def rule_based_telescope_detector(atel_, atel_text, file_atel_telescopes):
    g = Graph()
    g.parse("/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/telescope_observatory_survey.ttl", format="n3")
    
    with open("/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/dictionary_telescope_uri_int_id.json", "r") as fp:
        dict_uri_int = json.load(fp)
    
    
    atel_text_lower = atel_text.lower()

    dict_observatory    = find_entity(g, EX.observatory,    atel_text_lower, atel_text)
    dict_survey         = find_entity(g, EX.survey,         atel_text_lower, atel_text)
    dict_telescope      = find_entity(g, EX.telescope,      atel_text_lower, atel_text)
    dict_spacetelescope = find_entity(g, EX.spacetelescope, atel_text_lower, atel_text)
    dict_institution    = find_entity(g, EX.institution,    atel_text_lower, atel_text)

    atel_tso = []
    type_key = []
    uri_list = []
    sens_list = []

    for key in ["label", "altLabel", "hiddenLabel"]:
        list_key = dict_institution[key]["val"] + dict_spacetelescope[key]["val"] + dict_telescope[key]["val"] + dict_survey[key]["val"] + dict_observatory[key]["val"]
        atel_tso += list_key

        list_uri_key = dict_institution[key]["URI"] + dict_spacetelescope[key]["URI"] + dict_telescope[key]["URI"] + dict_survey[key]["URI"] + dict_observatory[key]["URI"]
        uri_list += list_uri_key
        
        sens_list += dict_institution[key]["Sensitivity"] + dict_spacetelescope[key]["Sensitivity"] + dict_telescope[key]["Sensitivity"] + dict_survey[key]["Sensitivity"] + dict_observatory[key]["Sensitivity"]

        type_key += [key]*len(list_key)
    
    dict_data = {"ATELNO": [atel_] * len(atel_tso), "PageTitle": atel_tso, "LabelType": type_key, "URI": uri_list, "Sensitivity": sens_list, "ATEL Sensitivity": [compute_sensitivity_int(sens_list)] * len(atel_tso), "PageID": [], "PageIDCounts": [-2] * len(atel_tso)}
    
    for uri_ in dict_data["URI"]:
        dict_data["PageID"].append(3 * dict_uri_int[str(uri_)])

    scores_ = ["SearchScore", "LevenshteinScore", "GraphScore", "OntologyLocalScore", "OntologyGlobalScore", "KeywordsScore", "MixedScore"]
    for score_ in scores_:
        dict_data[score_] = [1] * len(dict_data["ATELNO"])
    
    df_data = pd.DataFrame(dict_data)
    df_data.drop_duplicates(subset=['PageTitle'], inplace=True)

    df_data.to_csv(file_atel_telescopes, index=False)


if __name__ == "__main__":

    atel_text = "Przemyslaw R. Wozniak reports for OGLE team: An attempt to observe optical transient of GRB981226 was made in BeppoSAX 6' radius region reported by Di Ciolo et al. (IAUCirc 7074). On three nights following the announcement, Dec 27-29, approximately between 1:15 and 2:30 UT I collected 10 and 15-minute frames in I band, with the 1.3 m Warsaw University Observatory Telescope on Las Campanas. This amounted to 70,70,80 minutes of integration each night at 1.4, 1.3 and 1.2 seeing respectively. On the first night a faint object at R.A. = 23h29m27s.3, Decl. = -23d56'54 (J2000) with approximate magnitude I = 20.3 showed some evidence for decline of the flux. Two following nights did not confirm variability. It is most likely a faint galaxy close to detection limit on single exposures. I also looked at object reported by Castro-Tirado et al. (GCN 173) at R.A. = 23 29 35.0, Dec = -23 55 42 (J2000). On averages of frames from each night I can barely discern the object at estimated I = 21.4, close to detection limit, however I don't see evidence for variability in my data."
    atel_ = "ATEL #38"
    file_atel_telescopes = "test.csv"

    rule_based_telescope_detector(atel_, atel_text, file_atel_telescopes)
