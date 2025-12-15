import requests
from bs4 import BeautifulSoup as bs

import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt

# import numpy as np
from collections import defaultdict

from datetime import datetime

"""saving the dictionary i json format so we can use it later on"""
import json
def save_to_json(data, filename="counter.json"):
    serializable = {k: list(v) for k, v in data.items()}
    with open(filename, "w") as f:
        json.dump(serializable, f, indent=2)

session = requests.Session()

"""much better to make a dictionary for the people which will store 
the episode they had been shown in. Numpy array"""
page=wp=0
counter =defaultdict(list)
character, episode=[],[]
start = datetime.now()
ep = 0
bl = "https://onepiece.fandom.com/wiki/Chapter_"
plt.tick_params(axis='y', labelsize=0.5)
# wp = session.get("https://onepiece.fandom.com/wiki/Chapter_1")
# page=bs(wp.text, "html.parser").find("div", "mw-content-ltr")
while ep<=1168:
    ep+=1
    if not ep%100:
        print(ep , "Chapters completed")
    wp = session.get(f"{bl}{ep}")
    page = bs(wp.text, "html.parser").find("div", "mw-content-ltr")
    table = page.find("table", "CharTable")
    if table is None:
        ep-=1
        break
    ul = table.find_all("ul")
    li=[]
    for u in ul:
        li+=u.find_all("li")
    for l in li:
        t = l.get_text().split('(')[0].strip()
        counter[t].append(ep)
save_to_json(counter)

# plt.figure(figsize(1200,1200))
for label, data_list in counter.items():
    # For each key, plot its values. Matplotlib uses
    #  index as x-axis by default if only one list is provided.
    plt.scatter(data_list,[label]*len(data_list), 
    label=label, marker='o', s=3)


plt.xlabel("Chapters of appearance")
plt.ylabel("Characters")
plt.savefig("character_appearances_manga.png", dpi=300)
plt.show()
plt.close()
end = datetime.now()
print("time taken :" , (end-start))