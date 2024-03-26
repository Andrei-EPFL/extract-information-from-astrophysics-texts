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

if __name__ == "__main__":

    open_ontology()