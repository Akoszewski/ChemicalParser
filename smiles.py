import requests
from bs4 import BeautifulSoup, Tag
import time
import re
import os

import utils

def extractPubchemLink(soup, html):


def extractSMILES(html):
    soup = BeautifulSoup(html, 'html.parser')
    try:
        pubchemLink = extractPubchemLink(soup,html)
        print(pubchemLink)
        # title_span = soup.find('span', class_="mw-page-title-main")
        # title = title_span.contents[0]
        # a_smiles = soup.find('a', title='SMILES')
        # target_div = a_smiles.find_next('div', style="width: 240px; word-break: break-all;")
        # smiles = target_div.contents[0]
    except:
        return []
    # return title, smiles
    return []

class ChemElement:
    def __init__(self, name, SMILES):
        self.name = name
        self.SMILES = SMILES
        if isinstance(SMILES, Tag):
            self.SMILES = re.escape("</i>") + r"(.*?)" + re.escape("<i>")
    def toString(self):
        return self.name + " " + self.SMILES + "\n"

def readLinksFromFile(filename):
    links = []
    with open(filename, "r") as file:
        for line in file:
            links.append(line.strip())
    return links


def main():
    links = readLinksFromFile("linki.txt")
    chemElements = []
    with open("zwiazki.txt", "w") as file:
        linkCounter = 1
        for link in links:
            response = utils.getResponse(link)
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
