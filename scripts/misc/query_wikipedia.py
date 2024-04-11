# pip install sparqlwrapper
# https://rdflib.github.io/sparqlwrapper/

import sys
import pandas as pd
import numpy as np
import requests

from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import SKOS, DCTERMS, RDF, RDFS


def get_results(SEARCHPAGE):
    S = requests.Session()

    URL = "https://en.wikipedia.org/w/api.php"

    PARAMS = {
        "action": "query",
        "format": "json",
        "list": "search",
        "srsearch": SEARCHPAGE
    }

    R = S.get(url=URL, params=PARAMS)
    return R.json()["query"]["search"]


def open_ontology():
    G = Graph()

    G.parse("/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/object-type.ttl", format="ttl")
    
    dict_  = {"IVOA": [], "wikipedia_PageTitle":[], "wikipedia_PageID": []}
        
    for i, [s, p, o] in enumerate(G.triples((None, RDFS.comment, None))):
        # print(i, s, p, o)
        o = o.replace("http://www.w3.org/2000/01/rdf-schema#comment", "")
        page_title = get_results(o)[0]["title"]
        page_id    = get_results(o)[0]["pageid"]
        
        dict_["IVOA"].append(o)
        dict_["wikipedia_PageTitle"].append(page_title)
        dict_["wikipedia_PageID"].append(page_id)
        
#     G.serialize(destination="/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/telescope_observatory_survey_wikipedia_PageID.json", format="json-ld")

    df_ = pd.DataFrame(dict_)
    df_.to_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/sources_wikipediapageid.csv", index=False)

    
def clean_ontology():
    df_ = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/sources_wikipediapageid.csv")
    
    wrong_associations = ["Association of Stars", "Blue Object", "Bubble", "Cloud",
        "Cometary Globule / Pillar",
        "Dense Core",
        "Emission-line galaxy", 
        "Emission Object" ,
        "Eruptive Variable",
        "Evolved Star",
        "Far-IR source (λ >= 30 µm)",
        "Gamma-ray Source",
        "Galaxy towards a Cluster of Galaxies",
        "Galaxy towards a Group of Galaxies",
        "Galaxy in Pair of Galaxies",
        "Globule (low-mass dark cloud)",
        "Gravitational Source",
        "Horizontal Branch Star",
        "Interstellar Shell", 
        "High Velocity Star", 
        "Interacting Galaxies",
        "Not an Object (Error, Artefact, ...)",
        "Infra-Red Source",
        "Gravitational Lens System (lens+images)",
        "Gravitationally Lensed Image of a Galaxy",
        "Gravitationally Lensed Image",
        "Gravitationally Lensed Image of a Quasar",
        "LINER-type Active Galaxy Nucleus",
        "High Mass X-ray Binary",
        "Low Mass X-ray Binary",
        "Mid-IR Source (3 to 30 µm)",
        "Massive Star or its Remnant",
        "Moving Group",
        "Composite Object, Blend",
        "Near-IR Source (λ < 3 µm)",
        "Optical Source",
        "Outflow",
        "Pair of Galaxies",
        "Part of Cloud",
        "Part of a Galaxy",
        "High Proper Motion Star",
        "Pulsating Variable",
        "Centimetric Radio Source",
        "Metric Radio Source",
        "Millimetric Radio Source",
        "Sub-Millimetric Source",
        "Region defined in the Sky",
        "Rotating Variable",
        "Spectroscopic Binary",
        "Seyfert 1 Galaxy",
        "Seyfert 2 Galaxy",
        "Star Forming Region",
        "Stellar Stream",
        "Symbiotic Star",
        "Transient Event",
        "Object of Unknown Nature",
        "UV-emission Source",
        "Underdense Region of the Universe"]
    
    look_for_second_ranked_wikipage_id = ["Type II Cepheid Variable", "gamma Dor Variable"]

    maybe = ["Asymptotic Giant Branch Star", "Blue Compact Galaxy", "Cataclysmic Binary", 
        "Compact Group of Galaxies",
        "Dark Cloud (nebula)", 
        "Eclipsing Binary", 
        "Ellipsoidal Variable", 
        "Interstellar Filament",
        "Red Giant Branch star",
        "HI (21cm) Source",
        "Hot Subdwarf",
        "Main Sequence Star",
        "Evolved Supergiant"
        ]
    
    print(wrong_associations, len(wrong_associations))
    
    dict_  = {"IVOA": [], "wikipedia_PageTitle_0":[], "wikipedia_PageID_0": [], "wikipedia_PageTitle_1":[], "wikipedia_PageID_1": []}
    for wrong_ in wrong_associations:
        df_tmp = df_[df_["IVOA"] == wrong_]
        dict_["IVOA"].append(df_tmp["IVOA"].values[0])
        
        dict_["wikipedia_PageTitle_0"].append(df_tmp["wikipedia_PageTitle"].values[0])
        dict_["wikipedia_PageID_0"].append(df_tmp["wikipedia_PageID"].values[0])
        page_title_1 = get_results(wrong_)[1]["title"]
        page_id_1 = get_results(wrong_)[1]["pageid"]
        
        dict_["wikipedia_PageTitle_1"].append(page_title_1)
        dict_["wikipedia_PageID_1"].append(page_id_1)
   
    df_wrong = pd.DataFrame(dict_)    
    df_wrong.to_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/sources_wikipediapageid_wrong.csv")

   
    dict_  = {"IVOA": [], "wikipedia_PageTitle_0":[], "wikipedia_PageID_0": [], "wikipedia_PageTitle_1":[], "wikipedia_PageID_1": []}
    for maybe_ in maybe:
        df_tmp = df_[df_["IVOA"] == maybe_]
        dict_["IVOA"].append(df_tmp["IVOA"].values[0])
        
        dict_["wikipedia_PageTitle_0"].append(df_tmp["wikipedia_PageTitle"].values[0])
        dict_["wikipedia_PageID_0"].append(df_tmp["wikipedia_PageID"].values[0])
        page_title_1 = get_results(maybe_)[1]["title"]
        page_id_1 = get_results(maybe_)[1]["pageid"]
        
        dict_["wikipedia_PageTitle_1"].append(page_title_1)
        dict_["wikipedia_PageID_1"].append(page_id_1)
        
    df_maybe = pd.DataFrame(dict_)    
    df_maybe.to_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/sources_wikipediapageid_maybe.csv")

    dict_  = {"IVOA": [], "wikipedia_PageTitle":[], "wikipedia_PageID": []}
    for second_ in look_for_second_ranked_wikipage_id:
        df_tmp = df_[df_["IVOA"] == second_]
        dict_["IVOA"].append(df_tmp["IVOA"].values[0])
        
        page_title_1 = get_results(second_)[1]["title"]
        page_id_1 = get_results(second_)[1]["pageid"]
        
        dict_["wikipedia_PageTitle"].append(page_title_1)
        dict_["wikipedia_PageID"].append(page_id_1)
        
    df_maybe = pd.DataFrame(dict_)    
    df_maybe.to_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/sources_wikipediapageid_second_rank.csv")

    for wrong_ in wrong_associations + maybe + look_for_second_ranked_wikipage_id:
        df_tmp = df_[df_["IVOA"] == wrong_]    
        indx = df_tmp.index
        df_.drop(index=indx, inplace=True)
        
    df_.to_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/sources_wikipediapageid_good_incomplete.csv")
    print(np.unique(df_["wikipedia_PageID"], return_counts=True))
        
    
    
    
    
if __name__ == "__main__":

    # open_ontology()
    clean_ontology()    