import re
import requests
import argparse
import warnings
import user_agent
import pandas as pd
import os
warnings.filterwarnings('ignore')

url = "https://www.astronomerstelegram.org"
agent = user_agent.generate_user_agent()
headers = {'User-Agent': agent}
total_telegrams_pattern = re.compile(r"Selected of (\d{1,9}) Telegrams")



if __name__ == "__main__":

    resp = requests.get(url, headers=headers)
    total_telegrams = 16000
    print(f"There are {total_telegrams} telegrams!")

    for i in range(1, total_telegrams + 1):
        if not os.path.isfile(f"/home/jovyan/work/rule-based-source-and-telescope-detector/data/queried_atels/ATEL_{i}.dat"):
            print(f"Querying for telegram #{i}", flush=True)
            try:
                resp = requests.get(url, headers=headers, params=f"read={i}")
                resp.raise_for_status()
                with open(f"/home/jovyan/work/rule-based-source-and-telescope-detector/data/queried_atels/ATEL_{i}.dat", "w") as f:
                    f.write(resp.text)

            except Exception as e:
                print(f'An error occurred while querying for telegram #{i}', e)
    