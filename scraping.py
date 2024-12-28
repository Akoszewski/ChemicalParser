import requests
from bs4 import BeautifulSoup, Tag
import time
import re
import os

def getResponse(url, params=[], retries=2, delay=0.1):
    attempts = 0
    while attempts <= retries:
        response = getResponseOnce(url, params)
        if response:
            return response
        else:
            attempts += 1
            if attempts <= retries:
                print(f"Nie uzyskano odpowiedzi serwera, kolejna proba: ({attempts}/{retries})")
                time.sleep(delay)
    return None

def getResponseOnce(url, params=[]):
    try:
        response = requests.get(url, params=params, timeout=10)
        return response
    except requests.exceptions.Timeout:
        print(f"Exception: Timeout")
    except requests.exceptions.HTTPError as err:
        print(f"Exception: HTTP error: {err}")
    except requests.exceptions.RequestException as err:
        print(f"Exception: error: {err}")
    except Exception as err:
        print(f"Exception: niespodziewany wyjatek: {err}")
    return None

def removeDuplicates(orig_list):
    seen = set()
    unique_list = []
    for item in orig_list:
        if item not in seen:
            unique_list.append(item)
            seen.add(item)
    return unique_list

def extractLinksToChemicals():
    all_links = []
    
    chemicalsWebsite = getResponse("https://pl.wikipedia.org/wiki/Zwi%C4%85zki_chemiczne_wed%C5%82ug_pierwiastk%C3%B3w")

    soup = BeautifulSoup(chemicalsWebsite.content, 'html.parser')
    target_div = soup.find('div', class_='mw-content-ltr mw-parser-output')

    for p_element in target_div.find_all("p"):
        for a_element in p_element.find_all('a'):
            href = a_element.get('href', 'No_href')
            if href == "/wiki/Lista_pierwiastk%C3%B3w_chemicznych":
                break
            a_element = a_element.find_next('a')
            all_links.append("https://pl.wikipedia.org/" + href)
    return removeDuplicates(all_links)

def saveLinksToFile(links, filename):
    with open(filename, "w") as file:
        for element in links:
            file.write(f"{element}\n")

def readLinksFromFile(filename):
    links = []
    with open(filename, "r") as file:
        for line in file:
            links.append(line.strip())
    return links

def extractSMILES(html):
    soup = BeautifulSoup(html, 'html.parser')
    try:
        title_span = soup.find('span', class_="mw-page-title-main")
        title = title_span.contents[0]
        a_smiles = soup.find('a', title='SMILES')
        target_div = a_smiles.find_next('div', style="width: 240px; word-break: break-all;")
        smiles = target_div.contents[0]
    except:
        return []
    return title, smiles

class ChemElement:
    def __init__(self, name, SMILES):
        self.name = name
        self.SMILES = SMILES
        if isinstance(SMILES, Tag):
            self.SMILES = re.escape("</i>") + r"(.*?)" + re.escape("<i>")
    def toString(self):
        return self.name + " " + self.SMILES + "\n"

def main():
    if not os.path.exists("linki.txt"):
        links = extractLinksToChemicals()
        saveLinksToFile(links, "linki.txt")

    links = readLinksFromFile("linki.txt")
    chemElements = []
    with open("zwiazki.txt", "w") as file:
        linkCounter = 1
        for link in links:
            response = getResponse(link)
            res = extractSMILES(response.content)
            if len(res) == 2:
                chemEl = ChemElement(res[0], res[1])
                chemElements.append(chemEl)
                print(str(linkCounter) + " " + chemEl.toString())
                linkCounter += 1
        for chEl in chemElements:
            file.write(chEl.toString())
    print("Gotowe")

if __name__ == "__main__":
    main()
