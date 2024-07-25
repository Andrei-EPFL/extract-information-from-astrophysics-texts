import pandas as pd
import numpy as np
import random
import json

def split_text_radec_pos(text_):
    i_i = 0
    i_f = len(text_)

    total_ = []
    labels_ = []
    for i, (s_, e_) in enumerate(zip(start_, end_)):
        text_1 = text_[i_i: s_]
        ra_dec_pos = text_[s_: e_]
        text_2 = text_[e_: i_f]

        i_i = e_

        total_.append(text_1)
        total_.append(ra_dec_pos)
        labels_.append(0)
        labels_.append(2)

        if i == len(start_) - 1:
            total_.append(text_2)
            labels_.append(0)

    return total_, labels_

def split_my_texts_and_label(t_, label=0):
    list_words = t_.split(" ")
    list_labels = [label] * len(list_words)

    if label != 0:
        list_labels[0] = label - 1
    
    return list_words, list_labels


if __name__ == "__main__":

    df = pd.read_csv("../data/ATEL_RA_DEC_POSITIONS_CLEAN.csv")
    df_atels = pd.read_csv("../data/Processed_Atels.csv")
    atels_ = set(np.unique(df["ATELNO"].values))
    print(len(atels_))
    atels_train = set(random.sample(atels_, 5000))
    atels_val   = atels_ - atels_train

    dataset = []
    
    for i, atel_ in enumerate(atels_):

        text_  = df_atels["body"][df_atels["atelno"] == atel_].values[0]
        text_ = " ".join(text_.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")

        start_ = df["Start"][df["ATELNO"] == atel_].values
        end_ = df["End"][df["ATELNO"] == atel_].values
        indx_ = np.argsort(start_)
        start_ = start_[indx_]
        end_ = end_[indx_]
        # print(atel_, indx_)
        # print(text_[start_[0]:end_[0]])
        mini_texts, labels_mini_texts = split_text_radec_pos(text_)
        combined_mini_texts = "".join(mini_texts)
        if not combined_mini_texts == text_:
            print(atel_)
            continue
            
        list_words       = []
        list_word_labels = []
        for text_aux, label_aux in zip(mini_texts, labels_mini_texts):
            words_, labels_ = split_my_texts_and_label(text_aux, label_aux)

            list_words       += words_
            list_word_labels += labels_

        dataset.append({"id":str(i), "ATELNO": atel_ , "tokens": list_words, "ner_tags": list_word_labels})
        
            

    with open("../data/huggingface_dataset_atels_ra_dec.json", "w") as fp:
        json.dump(dataset , fp, indent=4)
    