# Ontology of telescopes

(Version 1.1, 28.02.2024)

The ontology of telescopes/observatories and surveys is stored:
1) in [telescope_observatory_survey.ttl](telescope_observatory_survey.ttl);
2) as a serialized triple statement in [Notation-3](https://rdflib.readthedocs.io/en/stable/intro_to_parsing.html) format
3) with predicates from:
    a) https://www.dublincore.org/specifications/dublin-core/dcmi-terms/
    b) https://www.w3.org/TR/skos-reference/
4) with sensitivities (telescope-types) from [IVOA-Messenger](https://www.ivoa.net/rdf/messenger/2020-08-26/messenger.html)
5) with additional concepts from [IVOA-UAT](https://www.ivoa.net/rdf/uat/2024-06-25/uat.html)

Most telescopes/observatories/surveys have been added queried from https://www.wikidata.org/wiki/. There are some that I have added by hand searching on the websites of:
1) ESA - https://sci.esa.int/web/home/-/51459-missions
2) NASA
3) ESO - https://www.eso.org/public/teles-instr/.



The plan is to improve this ontology by:
1) Getting feedback from astronomers
2) Adding info from  webistes like https://www.eso.org/public/about-eso/acronyms/

Disclaimer: The definition of what constitutes an "Observatory" or a "Telescope" can be refined in this ontology.
An important purpose of this ontology is to have the connections between different entities.

# Astronomical Objects Ontology

Direct [source](https://www.ivoa.net/rdf/object-type/2020-10-06/object-type.ttl): https://www.ivoa.net/rdf/object-type/2020-10-06/object-type.html

The ontology of objects is stored:
1) in [object-type.ttl](object-type.ttl);
2) as a triple statement

# Query Example

Please have a look at the [Jupyter Notebook](query_example.ipynb) in this folder.