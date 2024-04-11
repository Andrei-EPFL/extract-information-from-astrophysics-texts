# pip install sparqlwrapper
# https://rdflib.github.io/sparqlwrapper/

import sys
from SPARQLWrapper import SPARQLWrapper, JSON
import pandas as pd
import numpy as np
import requests

from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import SKOS, DCTERMS, RDF, RDFS

endpoint_url = "https://query.wikidata.org/sparql"


def get_results(endpoint_url, query):
    user_agent = "WDQS-example Python/%s.%s" % (sys.version_info[0], sys.version_info[1])
    # TODO adjust user agent; see https://w.wiki/CX6
    sparql = SPARQLWrapper(endpoint_url, agent=user_agent)
    sparql.setQuery(query)
    sparql.setReturnFormat(JSON)
    return sparql.query().convert()


def page_title_2_page_id(page_titles):
    url = (
    'https://en.wikipedia.org/w/api.php'
    '?action=query'
    '&prop=info'
    '&inprop=subjectid'
    '&titles=' + '|'.join(page_titles) +
    '&format=json')
    json_response = requests.get(url).json()

    title_to_page_id  = {page_info['title']: page_id for page_id, page_info in json_response['query']['pages'].items()}
    return title_to_page_id

def get_wikipedia_page_id(qID):

    query = """SELECT ?pageid ?name WHERE {
    VALUES (?item) {(wd:WIKIDATAQID)} 
    [ schema:about ?item ; schema:name ?name ;
      schema:isPartOf <https://en.wikipedia.org/> ]
     SERVICE wikibase:mwapi {
         bd:serviceParam wikibase:endpoint "en.wikipedia.org" .
         bd:serviceParam wikibase:api "Generator" .
         bd:serviceParam mwapi:generator "allpages" .
         bd:serviceParam mwapi:gapfrom ?name .
         bd:serviceParam mwapi:gapto ?name .
         ?pageid wikibase:apiOutput "@pageid" .
    }
}""".replace("WIKIDATAQID", qID)
    results = get_results(endpoint_url, query)
    return results["results"]["bindings"]


def open_ontology():
    G = Graph()

    G.parse("/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/telescope_observatory_survey.ttl", format="n3")
    
    list_ = []
    dict_  = {"wikidata_qID": [], "wikidata_qName": [], "wikipedia_PageTitle":[], "wikipedia_PageID": []}
    
    df_ = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/wikidataq_wikipediapageid.csv")
    
    for i, [s, p, o] in enumerate(G.triples((None, DCTERMS.identifier, None))):
        for s1, p1, o1 in G.triples((s, RDFS.label, None)):
            if len(o) > 1:
                print(o)
            else:
                qID = o.replace("http://www.wikidata.org/entity/", "")
                qID = qID.replace("https://www.wikidata.org/entity/", "")
                qID = qID.replace("https://www.wikidata.org/wiki/", "")
                if len(qID) != 0:
                    if qID[0] != "Q":
                        print(qID)
                    else:
                        # data = get_wikipedia_page_id(qID)
                        # print(qID, data)
                        # if len(data) != 0:
                            # list_.append(qID)
                        df_tmp = df_[df_["wikidata_qID"] == qID]
                        if len(df_tmp) != 0:
                            print(qID, df_tmp["wikipedia_PageID"].values[0])
                            G.add((s, DCTERMS.identifier, Literal(df_tmp["wikipedia_PageID"].values[0])))

                            # dict_["wikidata_qID"].append(qID)
                            # dict_["wikidata_qName"].append(o1)
                            # dict_["wikipedia_PageTitle"].append(data[0]["name"]["value"])
                            # dict_["wikipedia_PageID"].append(data[0]["pageid"]["value"])
    
    G.serialize(destination="/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/telescope_observatory_survey_wikipedia_PageID.json", format="json-ld")

    # df_ = pd.DataFrame(dict_)
    # df_.to_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/wikidataq_wikipediapageid.csv", index=False)

def create_save_df():
    G = Graph()

    G.parse("/home/jovyan/work/rule-based-source-and-telescope-detector/data/public_ontologies/telescope_observatory_survey.ttl", format="n3")
    
    list_ = []
    dict_  = {"wikidata_qID": [], "wikidata_qName": [], "wikipedia_PageTitle":[], "wikipedia_PageID": []}
    for i, [s, p, o] in enumerate(G.triples((None, DCTERMS.identifier, None))):
        # print(i, s, p, o)
        for s1, p1, o1 in G.triples((s, RDFS.label, None)):
            qID = o.replace("http://www.wikidata.org/entity/", "")
            qID = qID.replace("https://www.wikidata.org/entity/", "")
            qID = qID.replace("https://www.wikidata.org/wiki/", "")
            if len(qID) != 0:
                if qID[0] != "Q":
                    qID_n = qID.replace("https://en.wikipedia.org/wiki/", "")
                    if qID_n == qID:
                        print(qID)
                    else:
                        dict_results = page_title_2_page_id([qID_n])
                        for key in dict_results.keys():
                            dict_["wikidata_qID"].append(qID)
                            dict_["wikidata_qName"].append("I did not search it")
                        
                            dict_["wikipedia_PageTitle"].append(key)
                            dict_["wikipedia_PageID"].append(dict_results[key])

                else:
                    data = get_wikipedia_page_id(qID)
                    # print(qID, data)
                    if len(data) != 0:
                        dict_["wikidata_qID"].append(qID)
                        dict_["wikidata_qName"].append(o1)
                        dict_["wikipedia_PageTitle"].append(data[0]["name"]["value"])
                        dict_["wikipedia_PageID"].append(data[0]["pageid"]["value"])

    df_ = pd.DataFrame(dict_)
    df_.to_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/wikidataq_wikipediapageid_2.csv", index=False)

if __name__ == "__main__":

    create_save_df()
    # open_ontology()

    # dict_  = {"wikidataQ": [], "name":[], "wikipedia_PageID": []}

#     qID = "Q2632045"
#     data = get_wikipedia_page_id(qID)
    
#     dict_["wikidataQ"].append(qID)
#     dict_["name"].append(data[0]["name"]["value"])
#     dict_["wikipedia_PageID"].append(data[0]["pageid"]["value"])

#     df_ = pd.DataFrame(dict_)
#     df_.to_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/wikidataq_wikipediapageid.csv", index=False)