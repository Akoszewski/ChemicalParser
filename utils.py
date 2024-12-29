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