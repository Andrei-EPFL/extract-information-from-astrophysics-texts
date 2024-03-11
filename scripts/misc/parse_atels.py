import pandas as pd
import glob
import sys
from bs4 import BeautifulSoup
import re
import os

title_pattern = re.compile(r"ATel #(\d{1,9}): (.*)")
related_pattern = re.compile(r"read=(\d{1,9})")
body_pattern = re.compile(r"Tweet(.*?)(Related \d{1,9}|\[ Telegram Index \])")
broken_body_pattern = re.compile(r"Tweet(.*)")  # look 3015
total_telegrams_pattern = re.compile(r"Selected of (\d{1,9}) Telegrams")


def extract_related_ids(soup):
    related = []
    related_tag = soup.find('a', string=" Related ")
    if related_tag:
        for parent in related_tag.parent:
            related.extend(related_pattern.findall(str(parent)))
    return related


def extract_subjects(soup):
    subjects = list()
    p_tags = soup.find_all("p")
    for tag in p_tags:
        try:
            if "subjects" in tag.attrs['class']:
                subjects = tag.text.replace("Subjects: ", "")
        except: pass
    return subjects


def extract_body(soup):
    test_text = soup.text.replace('\n', ' ').replace('   ', ' ').replace('  ', ' ').replace('  ', ' ').replace('  ', ' ')
    try:
        body = body_pattern.findall(test_text)[0][0].strip()
    except:
        print('broken body')
        body = broken_body_pattern.findall(test_text)[0].strip()
    return body


def find_largest_div(atel_, soup):
    divs = soup.find_all("div")
    # print(f"This ATel has {len(divs)} divisions")
    
    size_, index_ = 0, 0
    for i, div_ in enumerate(divs):
        subjects = extract_subjects(div_)
        if (len(div_) > size_) & (len(subjects) != 0):
            size_  = len(div_)
            index_ = i

    div_i = divs[index_]
    subjects = extract_subjects(div_i)
    
    if len(subjects) == 0:
        print(atel_, div_i)
        sys.exit()
    return div_i


if __name__ == "__main__":

    path = "../../data/queried_atels/"

    
    cols = ['atelno', 'title', 'date', 'authors', 'credential_certification', 'subjects', 'body', 'related_ids']
    for i, atelno in enumerate(range(1, 16001)):
        if not os.path.isfile(f"../../data/processed_atels/ATEL_{atelno}.csv"):
            with open(path + f"ATEL_{atelno}.dat", "r") as f:
                try:
                    df = pd.DataFrame([], columns=cols)

                    text = f.read()
                    text.replace("&#56319", "")
                    text.replace("&#57013", "")
                    text.replace("&#56992", "")
                    
                    # parse
                    soup = BeautifulSoup(text, "html.parser")
                    # extract id and title
                    index, title = int(title_pattern.match(soup.title.text.strip()).group(1)), title_pattern.match(
                        soup.title.text.strip()).group(2)
                    # extract related ids
                    related_ids = extract_related_ids(soup)
                    # extract authors and publication date
                    strong_tags = soup.find_all("strong")
                    authors, date = strong_tags[0].text, strong_tags[1].text
                    # extract cred certification
                    credential_certification = soup.find_all("em")[1].text.replace("Credential Certification: ", "")
                    # subjects
                    subjects = extract_subjects(soup)
                    # body
                    body = extract_body(soup)
                    

                    df.loc[0] = [f"ATEL #{atelno}", title, date, authors, credential_certification, subjects, body, related_ids]
                    df.to_csv(f"../../data/processed_atels/ATEL_{atelno}.csv")
                
                except Exception as e:
                    print(f'An error occurred while querying for telegram #{atelno}', e)

    print("Done")
    # df.to_csv("../../data/Processed_Atels_16000.csv")
    # df.to_pickle("../../data/Processed_Atels.pkl")
    print("Saved")

    