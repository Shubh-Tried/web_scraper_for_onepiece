import requests
from bs4 import BeautifulSoup as bs

import matplotlib.pyplot as plt

import numpy as np
from collections import defaultdict

from datetime import datetime

# link = "https://onepiece.fandom.com/wiki/Episode_1"

# ff = webdriver.Firefox()
# ff.get(link)

# wp = requests.get(link)
# page = bs(wp.text, "html.parser")
# page =page.find("div", "mw-content-ltr")
# page = page


session = requests.Session()



"""much better to make a dictionary for the people which will store 
the episode they had been shown in. Numpy array"""
page=wp=0
counter =defaultdict(list)
character, episode=[],[]
start = datetime.now()
ep = 1
bl = "https://onepiece.fandom.com/wiki/Episode_"
plt.tick_params(axis='y', labelsize=2)
while ep<=1152:
    print(ep)
    # ep =page.find("span", "mw-page-title-main")
    # ep = ep.get_text().split()[-1]
    wp = session.get(f"{bl}{ep}")
    page = bs(wp.text, "html.parser").find("div", "mw-content-ltr")
    ul = page.find_all("ul")
    # print(ul[1].text)
    li = ul[1].find_all("li")
    for l in li:
        t = l.get_text().split('(')[0].strip()
        counter[t].append(ep)
        # character.append(t)
        # episode.append(ep)
        # print(t)

    tb = page.find_all("table", "toccolours")
    tb = tb[0]
    a = tb.find_all("a")
    # if(a[-1].get_text()!= "Next Episode"):
    #     break
    # else:
    #     page = bs(requests.get(bl + a[-1].get("href")).text, "html.parser").find("div", "mw-content-ltr")
    ep = ep+1
    # break
# print(counter)
# ff.close()

# plt.figure(figsize(1200,1200))
for label, data_list in counter.items():
    # For each key, plot its values. Matplotlib uses index as x-axis by default if only one list is provided.
    plt.scatter(data_list,[label]*len(data_list), label=label, marker='o', s=3)

# plt.scatter(episode, character, marker='o', s=3 )

plt.xlabel("Episodes of appearance")
plt.ylabel("Characters")
# plt.show()
plt.savefig("character_appearances.png", dpi=300)
plt.close()

end = datetime.now()
print("time take :" , (end-start))