import pandas as pd
import numpy as np
import random
import json


def split_text_radec_pos(text_, All_labels, start_, end_):
    O_label, B_label, I_label = All_labels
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
        labels_.append(O_label)
        labels_.append(I_label)

        if i == len(start_) - 1:
            total_.append(text_2)
            labels_.append(O_label)

    return total_, labels_

def split_my_texts_and_label(t_, All_labels, label=0):
    O_label, B_label, I_label = All_labels
    
    list_words = t_.split(" ")
    list_labels = [label] * len(list_words)

    if label != O_label:
        list_labels[0] = B_label

    return list_words, list_labels


def main():
    
    df = pd.read_csv("../data/ATEL_RA_DEC_POSITIONS_CLEAN.csv")
    df_atels = pd.read_csv("../data/Processed_Atels.csv")
    atels_ = set(np.unique(df["ATELNO"].values))
    print(len(atels_))
    atels_train = set(random.sample(atels_, 5500))
    atels_val   = atels_ - atels_train

    for all_labels, model_ in zip([[62, 3, 34], [0, 1, 2]], ["astroBERT", "BERT"]):        
        for test_train, atels_list in zip(["TRAIN", "VALIDATION"], [atels_train, atels_val]):
            dataset = []
            for i, atel_ in enumerate(atels_list):

                text_  = df_atels["body"][df_atels["atelno"] == atel_].values[0]
                text_ = " ".join(text_.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")

                start_ = df["Start"][df["ATELNO"] == atel_].values
                end_ = df["End"][df["ATELNO"] == atel_].values
                indx_ = np.argsort(start_)
                start_ = start_[indx_]
                end_ = end_[indx_]
                # print(atel_, indx_)
                # print(text_[start_[0]:end_[0]])
                mini_texts, labels_mini_texts = split_text_radec_pos(text_, all_labels, start_, end_)
                combined_mini_texts = "".join(mini_texts)
                if not combined_mini_texts == text_:
                    print(atel_)
                    continue

                list_words       = []
                list_word_labels = []
                for text_aux, label_aux in zip(mini_texts, labels_mini_texts):
                    words_, labels_ = split_my_texts_and_label(text_aux, all_labels, label_aux)

                    list_words       += words_
                    list_word_labels += labels_

                dataset.append({"id":str(i), "ATELNO": atel_ , "tokens": list_words, "ner_tags": list_word_labels})



            with open(f"../data/huggingface_dataset_atels_ra_dec_{test_train}_{len(atels_list)}_{model_}.json", "w") as fp:
                json.dump(dataset , fp, indent=4)
                
def main_phrases():
    
    df = pd.read_csv("../data/ATEL_RA_DEC_PHRASE_POSITIONS_CLEAN.csv")
    atels_ = set(np.unique(df["ATELNO"].values))
    print(len(atels_))
    atels_train = set(random.sample(atels_, 5500))
    atels_val   = atels_ - atels_train
    
    for all_labels, model_ in zip([[62, 3, 34], [0, 1, 2]], ["astroBERT", "BERT"]):        
        for test_train, atels_list in zip(["TRAIN", "VALIDATION"], [atels_train, atels_val]):
            dataset = []
            id_co = 0
            for i, atel_ in enumerate(atels_list):
                
                df_tmp2 = df[df["ATELNO"] == atel_]
                phrases_, c = np.unique(df_tmp2["Text"].values, return_counts=True)
                for p_n, phrase_ in enumerate(phrases_):
                    df_tmp0 = df_tmp2[df_tmp2["Text"] == phrase_]
        
                    start_ = df_tmp0["Start"].values
                    end_ = df_tmp0["End"].values
                    indx_ = np.argsort(start_)
                    start_ = start_[indx_]
                    end_ = end_[indx_]
                    # print(atel_, indx_)
                    # print(atel_, phrase_[start_[0]:end_[0]])
                    mini_texts, labels_mini_texts = split_text_radec_pos(phrase_, all_labels, start_, end_)
                    combined_mini_texts = "".join(mini_texts)
                    if not combined_mini_texts == phrase_:
                        print(atel_)
                        continue

                    list_words       = []
                    list_word_labels = []
                    for text_aux, label_aux in zip(mini_texts, labels_mini_texts):
                        words_, labels_ = split_my_texts_and_label(text_aux, all_labels, label_aux)

                        list_words       += words_
                        list_word_labels += labels_

                    dataset.append({"id":str(id_co), "ATELNO": atel_ , "tokens": list_words, "ner_tags": list_word_labels})
                    id_co += 1



            with open(f"../data/huggingface_dataset_atels_ra_dec_phrase_{test_train}_{len(atels_list)}_{model_}.json", "w") as fp:
                json.dump(dataset , fp, indent=4)

    
    
if __name__ == "__main__":
    # main()
    main_phrases()
    