import numpy as np
import pandas as pd
from aux_functions import find_sensitivity


def compute_loss_per_pair(model_file, init_sens, final_sens, final_single=True):
    model = np.load(model_file)
    pred_sens_vec  = model[init_sens, :]
    
    final_sens_vec = np.zeros(pred_sens_vec.shape)
    
    if single:
        _, list_b, _ = find_sensitivity(final_sens)
        for bit_ in list_b:
            final_sens_vec[bit_] = 1
    else:
        final_sens_vec[final_sens] = 1
        
        
    s_ = np.sum(pred_sens_vec)
    if s_ == 0:
        s_ = 1
    
    loss_ = np.sum(((pred_sens_vec / s_) - final_sens_vec)**2)
    
    print(np.argwhere(pred_sens_vec / s_), "\n\n" , np.argwhere(final_sens_vec), init_sens, list_b)
    return loss_
    

    
df_ref_train = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/probabilistic_models/ATEL_REFERENCES_15999_TRAIN.csv")
df_ref_test  = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/probabilistic_models/ATEL_REFERENCES_15999_TEST.csv")
df_sen       = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_TELESCOPES_TRIPLE_SENSITIVITY.csv")

    
main_model_path = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/probabilistic_models/"
    

m_1_l = 0
m_2_l = 0
m_3_l = 0
m_4_l = 0
    
for i, (atel_f, atel_s) in enumerate(zip(df_ref_train["Cited"], df_ref_train["ATELNO"])):
    sen_f = df_sen[df_sen["ATELNO"] == atel_f]["Sensitivity"].values
    sen_s = df_sen[df_sen["ATELNO"] == atel_s]["Sensitivity"].values
    
    if len(sen_f) != 0 and len(sen_s) != 0:
        init_sens  = sen_f[0]
        final_sens = sen_s[0]
        
        # m_1_l += compute_loss_per_pair(f"{main_model_path}/train_first_all_second_all.dat.npy", init_sens, final_sens, final_single=False)
        m_2_l += compute_loss_per_pair(f"{main_model_path}/train_first_all_second_single.dat.npy",       init_sens, final_sens, input_="all")
        m_3_l += compute_loss_per_pair(f"{main_model_path}/train_first_pairoftwo_second_single.dat.npy", init_sens, final_sens, input_="pairoftwo")
        m_4_l += compute_loss_per_pair(f"{main_model_path}/train_first_single_second_single.dat.npy",    init_sens, final_sens, input_="single")
        
        break
    if i%100 == 0:
        print(i)
    
print(m_1_l, m_2_l, m_3_l, m_4_l)