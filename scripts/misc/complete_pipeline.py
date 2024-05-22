import numpy as np
import pandas as pd

from pipeline_telescope import rule_based_telescope_detector
from pipeline_sources import rule_based_source_detector
from pipeline_source_classes import source_class, rule_based_class_detector



if __name__ == "__main__":



    atel_text = "Avishay Gal-Yam reports the following spectroscopic observations of supernovae by the CCCP, all obtained with the DBSP spectrograph mounted on the 200 Hale telescope at Palomar Observatory: A spectrum of SN 2005E (Graham & Li, IAUC # 8465 ) indicates a type Ib, consistent with the identification by Foley & Filippenko (same IAUC). A spectrum of SN 2004gz (Puckett & Cox, IAUC # 8460 ) indicates it is probably of type Ia, a few weeks after maximum light. A spectrum of SN 2005B (Lane, Gray & Boles, IAUC # 8462 ) indicates it is a young type II SN, with blue continuum and lines of Halpha and Hbeta. A spectrum of the SN candidate in IC983 circulated by Li confirms it is indeed a SN of type II, with red continuum and well evolved lines of Halpha and IR Ca triplet, suggesting it is probably quite old. Finally, we wish to clarify that the observations reported in our previous telegram (ATEL #391) were of SN 2004gw, and not SN 1994gw, and thank H. Yamaoka for alerting us to our error. "
    atel_ = "ATEL#392"
    
    
    file_atel_telescopes = f"{atel_}_TELESCOPES.csv"
    rule_based_telescope_detector(atel_, atel_text, file_atel_telescopes)


    file_atel_sources = f"{atel_}_SOURCES.csv"
    dict_path = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/dictionary_names_otypes.json"
    rule_based_source_detector(atel_, atel_text.lower(), file_atel_sources, dict_path)




    simbad_node_file = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/simbad_otypes_nodes.csv"

    file_atel_classes = f"{atel_}_CLASSES.csv"
    
    classes_1 = rule_based_class_detector(simbad_node_file, atel_text.lower())
    classes_2 = source_class(file_atel_sources, simbad_node_file)
    classes = classes_1 + classes_2

    if len(classes) != 0:
        out_classes = list(set(classes))

        dict_data = {"ATELNO": [atel_] * len(out_classes), "Source Classes": out_classes}
        df_data = pd.DataFrame(dict_data)
        df_data.to_csv(file_atel_classes)
