# pip install sparqlwrapper
# https://rdflib.github.io/sparqlwrapper/

import sys
# from SPARQLWrapper import SPARQLWrapper, JSON
import pandas as pd
import numpy as np

from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import SKOS, DCTERMS, RDF, RDFS

endpoint_url = "https://query.wikidata.org/sparql"


# def get_results(endpoint_url, query):
#     user_agent = "WDQS-example Python/%s.%s" % (sys.version_info[0], sys.version_info[1])
#     # TODO adjust user agent; see https://w.wiki/CX6
#     sparql = SPARQLWrapper(endpoint_url, agent=user_agent)
#     sparql.setQuery(query)
#     sparql.setReturnFormat(JSON)
#     return sparql.query().convert()



# ?item wdt:P31 wd:Q1254933. # Must be a cat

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
    print(query)
    # results = get_results(endpoint_url, query)

    # return results["results"]["bindings"]



if __name__ == "__main__":
    data = get_wikipedia_page_id("Q2632045")

#     dict_  = {"wiki": [], "survey":[]}
#     for item in data:
#         dict_["wiki"].append(item["item"]["value"])
#         dict_["survey"].append(item["itemLabel"]["value"])

#     df_ = pd.DataFrame(dict_)
#     df_.to_csv("../survey_data.csv")