import requests
from bs4 import BeautifulSoup
import time

response = requests.get("https://pl.wikipedia.org/wiki/Chlorek_aktynu(III)", params=[], timeout=10)
soup = BeautifulSoup(response.content, 'html.parser')

title_span = soup.find('span', class_="mw-page-title-main")
title = title_span.contents[0]
a_smiles = soup.find('a', title='SMILES')
target_div = a_smiles.find_next('div', style="width: 240px; word-break: break-all;")
smiles = target_div.contents[0]
print(title)
print(smiles)
