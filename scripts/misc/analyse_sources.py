import pandas as pd
import numpy as np


def analyse(infile):
    df = pd.read_csv(infile)
    df.dropna(inplace=True)
    print(df)
    raw_  = np.unique(df["Raw Source Name"].values)
    print(df["Main ID (Simbad)"].values)

    main_ = np.unique(df["Main ID (Simbad)"].values) 
    
    print(len(raw_), len(main_))
    
    
if __name__ == "__main__":
    data_path = "/home/jovyan/work/rule-based-source-and-telescope-detector/data/"
    infile   = f"{data_path}/ATEL_SOURCES_MAIN_ID_OTYPE.csv"
    analyse(infile)