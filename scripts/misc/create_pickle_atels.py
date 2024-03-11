import pandas as pd
import glob



path = "../../data/queried_atels/"

dict_ = {"number": [], "Text processed": []}

for i in range(1, 16001):
    if (i < 12500) and (i>11000):
        with open(path + f"ATEL_{i}.dat", "r") as f:
            text = f.read()
            dict_["number"].append(f"ATEL #{i}")
            dict_["Text processed"].append(text)
        
        
    
df = pd.DataFrame(dict_)
print(df)
df.to_pickle("../../data/Processed_Atels.pkl")