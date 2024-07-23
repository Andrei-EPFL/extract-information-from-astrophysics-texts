import pandas as pd
import numpy as np
import spacy
from spacy.util import filter_spans
from spacy.tokens import DocBin
import pickle
import sys
import random


def aux_dataset(atels, df_atels, df, output_file):
    nlp = spacy.blank('en')
    db = DocBin()

    for atel_ in atels:
        text = df_atels["body"][df_atels["atelno"]==atel_].values[0]
        text = " ".join(text.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-")
        doc = nlp(text)
        label = "POSITION"

        df_tmp = df[df["ATELNO"] == atel_]
        ents = []
        for start, end in zip(df_tmp["Start"], df_tmp["End"]):
            span = doc.char_span(start, end, label=label, alignment_mode="contract")
            if span == None:
                span = doc.char_span(start, end, label=label, alignment_mode="expand")
                if span == None:
                    print(atel_, start, end)
        
            ents.append(span)

        doc.ents = filter_spans(ents)
        db.add(doc)
    
    db.to_disk(output_file)


def create_spacy_training_validation_datasets(file_atels, file_atel_ra_dec):
    
    df_atels   = pd.read_csv(file_atels)
    df         = pd.read_csv(file_atel_sources)
    
    atels_ = set(np.unique(df_atels["atelno"]))
    print(f"There are {len(atels_)} atels")
    
    atels_train = set(random.sample(atels_, 9000))
    atels_val   = atels_ - atels_train
    with open("/home/jovyan/work/rule-based-source-and-telescope-detector/data/spacy/validation_atels.dat", "wb") as fp:
        pickle.dump(atels_val, fp)

    print("Training:", len(atels_train))
    print("Validation:", len(atels_val))

    aux_dataset(atels_train, df_atels, df, "/home/jovyan/work/rule-based-source-and-telescope-detector/data/spacy/spacy_train_dataset.spacy")
    aux_dataset(atels_val,   df_atels, df, "/home/jovyan/work/rule-based-source-and-telescope-detector/data/spacy/spacy_val_dataset.spacy")


if __name__ == "__main__":
    
    file_atels   = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/Processed_Atels.csv"
    # file_atels             = sys.argv[1]
    file_atel_sources      = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_RA_DEC_POSITIONS.csv"
    # file_atel_sources      = sys.argv[2]
    create_spacy_training_validation_datasets(file_atels, file_atel_sources)
