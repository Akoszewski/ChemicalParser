import requests
from bs4 import BeautifulSoup
import re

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

def extractSMILES(html):
    soup = BeautifulSoup(html, 'html.parser')
    shooters_list = soup.find('ul', class_='list-details--shooters')
    pattern = re.compile(r'^\d+(\+\d+)?\.$')
    goals_hosts = []
    goals_guests = []
    if shooters_list:
        list_items = shooters_list.find_all('li', class_='list-details__item')
        for i, list_item in enumerate(list_items):
            td_elements = list_item.find_all('td', style=True)
            for td in td_elements:
                text = td.text.strip()
                if pattern.match(text):
                    goal = text.rstrip('.')
                    if i == 0:
                        goals_hosts.append(goal)
                    else:
                        goals_guests.append(goal)
    return [' '.join(goals_hosts), ' '.join(goals_guests)]

def extractLinksToChemicals():
    all_links = []
    seen_links = set()

    chemicalsWebsite = getResponse("https://pl.wikipedia.org/wiki/Zwi%C4%85zki_chemiczne_wed%C5%82ug_pierwiastk%C3%B3w")

    soup = BeautifulSoup(chemicalsWebsite.content, 'html.parser')
    target_div = soup.find('div', class_='mw-content-ltr mw-parser-output')

    h2_element = target_div.find('h2')
    result = ""
    while h2_element:
        a_element = h2_element.find_next('a')
        isTitle = True
        while a_element:
            if not isTitle:
                href = a_element.get('href', 'No_href')
                title = a_element.get('title', 'No_title')
                result += title + "\t" + href + "\n"
                a_element = a_element.find_next('a')
                all_links.append(href)
            else:
                isTitle = False
        h2_element = h2_element.find_next('h2')
    
    filename = "zwiazki.txt"
    file = open(filename, 'w')
    file.write(result)
    file.close()

    return all_links


def main():    
    extractLinksToChemicals()
    print("Gotowe")

if __name__ == "__main__":
    main()
