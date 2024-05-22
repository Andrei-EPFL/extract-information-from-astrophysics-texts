import numpy as np
import pandas as pd
import os
from aux_functions import find_sensitivity


# Defining the softmax function
def softmax(values):
 
    # Computing element wise exponential value
    exp_values = np.exp(values)
 
    # Computing sum of these values
    exp_values_sum = np.sum(exp_values)
 
    # Returing the softmax output.
    return values - np.log(exp_values_sum)


def cross_entropy(y_pred, y_true):

    # computing softmax values for predicted values
    # print(y_pred)
    # exit()
    y_pred = softmax(y_pred)

    loss = 0
    # Doing cross entropy Loss
    for i in range(len(y_pred)):
        # Here, the loss is computed using the
        # above mathematical formulation.
        loss = loss + (-1 * y_true[i]*(y_pred[i]))

    return loss


def compute_loss_per_pair(pred_sens_vec, second_sens_vec, norm_="max"):
    # pred_sens_vec *= 0

    if norm_ == "max":
        norm_fac = np.max(pred_sens_vec)
    elif norm_ == "sum":
        norm_fac = np.sum(pred_sens_vec)
    else:
        print("wrong norm fac")
        norm_fac = 1
        
        
    if norm_fac == 0:
        norm_fac = 1
    
    # print(norm_fac, "tt")
    normalized_pred_sens_vec = pred_sens_vec / norm_fac
    # normalized_pred_sens_vec[normalized_pred_sens_vec < 0.3] = 0
    # normalized_pred_sens_vec[normalized_pred_sens_vec >= 0.3] = 1
    diff = normalized_pred_sens_vec - second_sens_vec
    LSE = np.sum((diff)**2)
    LAE = np.sum(np.abs(diff))
    return LSE, LAE, cross_entropy(normalized_pred_sens_vec, second_sens_vec)


def prepare_sensitivity_vector(model, sensitivity, type_=None):    
    sens_vec = np.zeros(model.shape[0])
    
    if type_ == "all":
        sens_vec[sensitivity] = 1
    
    elif type_ == "single":
        _, list_b, _ = find_sensitivity(sensitivity)
        for bit_ in list_b:
            sens_vec[bit_] = 1

    elif type_ == "pairoftwo":
        _, _, list_b_12 = find_sensitivity(sensitivity)
        for bit_ in list_b_12:
            sens_vec[bit_] = 1
    else:
        print(f"You chose {type_}. This does not exist!")
        os._exit()
    
    sens_vec[0] = 0
    return sens_vec

def compute_loss_for_model(model_file, first_sens, second_sens, first_type_="pairoftwo", second_type_="single", norm_="max"):
    model = np.load(model_file)
    pred_sens_vec = np.zeros(model.shape[0])

    first_sens_vec  = prepare_sensitivity_vector(model, first_sens, type_=first_type_)
    second_sens_vec = prepare_sensitivity_vector(model, second_sens, type_=second_type_)

    bits_sens_vec = np.argwhere(first_sens_vec)
    
    if bits_sens_vec.shape[0] == 1:
        bits_sens_vec = [bits_sens_vec.squeeze()]
    else:
        bits_sens_vec = bits_sens_vec.squeeze()
    
    if first_type_ == "all":
        pred_sens_vec  = model[first_sens, :]
        pred_sens_vec[0] = 0
    elif first_type_ == "single" or first_type_ == "pairoftwo":
        for bit_ in bits_sens_vec:
            y__ = model[bit_, :]
            y__[0] = 0
            if norm_ == "max":
                norm_fac = np.max(y__)
            elif norm_ == "sum":
                norm_fac = np.sum(y__)
            else:
                print("wrong norm fac")
                norm_fac = 1
            if norm_fac == 0:
                norm_fac = 1

            pred_sens_vec += (y__) #/ norm_fac)
            # print(norm_fac)
    else:
        print(f"You chose {type_}. This does not exist!")
        os._exit()
    return compute_loss_per_pair(pred_sens_vec, second_sens_vec, norm_=norm_)
    
df_ref_train = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/probabilistic_models/ATEL_REFERENCES_15999_TRAIN.csv")
df_ref_test  = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/probabilistic_models/ATEL_REFERENCES_15999_TEST.csv")
df_ref_all   = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_REFERENCES_15999.csv")
df_sen       = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/ATEL_TELESCOPES_TRIPLE_SENSITIVITY.csv")
df_ref_sens = pd.read_csv("/home/jovyan/work/rule-based-source-and-telescope-detector/data/probabilistic_models/ATEL_REF_SEN_no_tel_repetition.csv")

df_compute = df_ref_sens

main_model_path = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/probabilistic_models/"

m_1_lse_t = 0
m_2_lse_t = 0
m_3_lse_t = 0
m_4_lse_t = 0
m_5_lse_t = 0

m_1_lae_t = 0
m_2_lae_t = 0
m_3_lae_t = 0
m_4_lae_t = 0
m_5_lae_t = 0

m_1_cre_t = 0
m_2_cre_t = 0
m_3_cre_t = 0
m_4_cre_t = 0
m_5_cre_t = 0

counter = 0

for i, (atel_f, sen_f, atel_s, sen_s) in enumerate(zip(df_ref_sens["Cited"], df_ref_sens["Cited_sens"], df_ref_sens["ATELNO"], df_ref_sens["ATELNO_sens"])):

# for i, (atel_f, atel_s) in enumerate(zip(df_compute["Cited"], df_compute["ATELNO"])):
#     sen_f = df_sen[df_sen["ATELNO"] == atel_f]["Sensitivity"].values
#     sen_s = df_sen[df_sen["ATELNO"] == atel_s]["Sensitivity"].values

    # if len(sen_f) != 0 and len(sen_s) != 0:
    first_sens  = sen_f
    second_sens = sen_s
    if first_sens == 0 or second_sens == 0:
        counter += 1
    else:
        [m_1_lse, m_1_lae, m_1_cre] = compute_loss_for_model(f"{main_model_path}/first_all_second_all_no_repetition.dat.npy",          first_sens, second_sens, first_type_="all",       second_type_="all"   , norm_="sum")
        m_1_lse_t += m_1_lse
        m_1_lae_t += m_1_lae 
        m_1_cre_t += m_1_cre 

        [m_2_lse, m_2_lae, m_2_cre] = compute_loss_for_model(f"{main_model_path}/first_all_second_single_no_repetition.dat.npy",       first_sens, second_sens, first_type_="all",       second_type_="single", norm_="max")
        m_2_lse_t += m_2_lse
        m_2_lae_t += m_2_lae 
        m_2_cre_t += m_2_cre 

        [m_3_lse, m_3_lae, m_3_cre] = compute_loss_for_model(f"{main_model_path}/first_pairoftwo_second_single.dat_no_repetition.npy", first_sens, second_sens, first_type_="pairoftwo", second_type_="single", norm_="max")
        m_3_lse_t += m_3_lse
        m_3_lae_t += m_3_lae 
        m_3_cre_t += m_3_cre 

        [m_4_lse, m_4_lae, m_4_cre] = compute_loss_for_model(f"{main_model_path}/first_single_second_single_no_repetition.dat.npy",    first_sens, second_sens, first_type_="single",    second_type_="single", norm_="max")
        m_4_lse_t += m_4_lse
        m_4_lae_t += m_4_lae 
        m_4_cre_t += m_4_cre

        # [m_5_lse, m_5_lae, m_5_cre] = compute_loss_for_model(f"{main_model_path}/first_all_second_all_no_repetition.dat.npy",    first_sens, second_sens, first_type_="single",    second_type_="single", norm_="max")
        # m_5_lse_t += m_5_lse
        # m_5_lae_t += m_5_lae 
        # m_5_cre_t += m_5_cre
        
    if i%1000 == 0:
        print(i)

print(counter)
size_ = len(df_compute["Cited"]) - counter

print("LSE", m_1_lse_t / size_, m_2_lse_t / size_, m_3_lse_t / size_, m_4_lse_t / size_, m_5_lse_t / size_)
print("LAE", m_1_lae_t / size_, m_2_lae_t / size_, m_3_lae_t / size_, m_4_lae_t / size_, m_5_lae_t / size_)
print("CRE", m_1_cre_t / size_, m_2_cre_t / size_, m_3_cre_t / size_, m_4_cre_t / size_, m_5_cre_t / size_)

print("Reference simple 0 prediction:")
print("LSE 0.8933649289099526 1.7367035281727226 1.7367035281727226 1.7367035281727226 1.7367035281727226")
print("LAE 0.8933649289099526 1.7367035281727226 1.7367035281727226 1.7367035281727226 1.7367035281727226")
print("CRE 4.511364252921647  8.770102744554444  8.770102744554444  8.770102744554444  8.770102744554444")