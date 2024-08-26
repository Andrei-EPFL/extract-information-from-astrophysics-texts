import pandas as pd
import numpy as np
import json
import re
import sys

from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import SKOS, DCTERMS, RDF, RDFS
EX = Namespace("https://odahub.io/ontology#")
g_label_site = len("http://www.w3.org/2000/01/rdf-schema#label")


def return_uri(g, label_type, telescope):
    
    uri_list = []
    if label_type == "label":
        for uri, p, label_telescope in g.triples((None, RDFS.label, Literal(telescope))):
            uri_list.append(uri)

    elif label_type == "hiddenLabel":
        for uri, p, label_telescope in g.triples((None, SKOS.hiddenLabel, Literal(telescope))):
            uri_list.append(uri)

    elif label_type == "altLabel":
        for uri, p, label_telescope in g.triples((None, SKOS.altLabel, Literal(telescope))):
            uri_list.append(uri)

    return uri_list
    
def clean_telescope_detector(file_atel_telescopes, output_):
    g = Graph()
    g.parse("/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/telescope_observatory_survey.ttl", format="n3")
    
    df_tel = pd.read_csv(file_atel_telescopes)
    
    uri_list = []
    atels_ = []
    for i in range(0, len(df_tel)):
        df_i = df_tel.iloc[[i]]

        label_type = df_i["LabelType"].values[0]
        telescope  = df_i["Telescopes"].values[0]
        try:
            val_ = int(df_i["ATELNO"].values[0])
            atels_.append(f"GCN #{val_}")
        except ValueError:
            atels_.append(df_i["ATELNO"].values[0])
            pass  # it was a string, not an int.

        
        uri_list1 = return_uri(g, label_type, telescope)
        uri_list += uri_list1
        # print(i, len(df_tel))
        
        if len(uri_list1)!=1:
            print(i, len(df_tel), uri_list1, label_type, telescope, df_i["ATELNO"].values[0])

    print(len(df_tel), len(uri_list))

    dict_data = {"ATELNO": atels_, "Telescopes": list(df_tel["Telescopes"].values), "LabelType": list(df_tel["LabelType"].values), "URI": uri_list}
    df_data = pd.DataFrame(dict_data)
    df_data.to_csv(output_)
    
    

if __name__ == "__main__":
    

    file_atel_telescopes = sys.argv[1]#"/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_TELESCOPES_TRIPLE.csv"
    output_              = sys.argv[2]#"/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_TELESCOPES_TRIPLE_CLEAN.csv"

    clean_telescope_detector(file_atel_telescopes, output_)

