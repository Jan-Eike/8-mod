# %%
import re
from tkinter import Tk
import pandas as pd

map_description = Tk().clipboard_get()
map_description

map_multiplier = re.findall(r'Map Tier: 17\n(.*)\n--------\nItem', map_description, flags=re.DOTALL)[0].split("\n")
deli = re.findall(r'Players in Area are (\d+)\%\sDelirious', map_description, flags=re.DOTALL)

multiplier_pairs = {}
for multiplier in map_multiplier:
    multiplier_description = multiplier[:-13]
    tmp = re.findall(r'(.*):[ ]\+(.*)', multiplier_description)[0]
    multiplier_pairs[tmp[0].replace(" ", "_")] = [int(tmp[1])]

multiplier_pairs["Delirium"] = [int(deli[0])] if len(deli) != 0 else 0

df = pd.DataFrame(columns=["Item_Quantity","Item_Rarity","Monster_Pack_Size","More_Maps","More_Currency","More_Scarabs","Quality","Delirium","Altar_IIQ","Altar_IIR","Map_Drops"])
df.loc[0] = [0 for _ in range(11)]

print(multiplier_pairs)
df.loc[[0], multiplier_pairs.keys()] = multiplier_pairs.values()

df.to_csv('./../data/t17_8mod.csv', mode='a', header=False, index=False)