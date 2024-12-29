import requests
from bs4 import BeautifulSoup, Tag
import time
import re
import os

import utils

def removeFromLinks(links, phrase):
    return [item for item in links if phrase not in item]

def fixWrongLinks(links):
    links = links[4:] # usuwa blednie wyscrapowane linki
    links = removeFromLinks(links, "Kompleks_miedziowy_chlorofilu")
    return links

def extractLinksToChemicals():
    all_links = []

    chemicalsWebsite = utils.getResponse("https://pl.wikipedia.org/wiki/Zwi%C4%85zki_chemiczne_wed%C5%82ug_pierwiastk%C3%B3w")

    soup = BeautifulSoup(chemicalsWebsite.content, 'html.parser')
    target_div = soup.find('div', class_='mw-content-ltr mw-parser-output')

    for p_element in target_div.find_all("p"):
        for a_element in p_element.find_all('a'):
            href = a_element.get('href', 'No_href')
            if href == "/wiki/Lista_pierwiastk%C3%B3w_chemicznych":
                break
            a_element = a_element.find_next('a')
            all_links.append("https://pl.wikipedia.org/" + href)
    
    links = fixWrongLinks(all_links)
    return utils.removeDuplicates(links)

def saveLinksToFile(links, filename):
    with open(filename, "w") as file:
        for element in links:
            file.write(f"{element}\n")

def main():
    links = extractLinksToChemicals()
    saveLinksToFile(links, "linki.txt")

main()
