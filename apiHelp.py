import requests

def getDataFromAPI(url):
    try:
        response = requests.get(url)
        return response.json()
    except:
        print("Something Went Wrong")
        return None