import requests
from config import BASE_URL



# GET ALL DATASETS

def get_all_datasets():

    response = requests.get(f"{BASE_URL}/datasets")

    if response.status_code == 200:
        return response.json()

    return []


# GET DATASET BY ID

def get_dataset(dataset_id):

    response = requests.get(
        f"{BASE_URL}/datasets/{dataset_id}"
    )

    if response.status_code == 200:
        return response.json()

    return None


# ADD DATASET

def add_dataset(data):

    response = requests.post(
        f"{BASE_URL}/datasets",
        json=data
    )

    return response.json()


# UPDATE DATASET

def update_dataset(dataset_id, data):

    response = requests.put(
        f"{BASE_URL}/datasets/{dataset_id}",
        json=data
    )

    return response.json()



# DELETE DATASET

def delete_dataset(dataset_id):

    response = requests.delete(
        f"{BASE_URL}/datasets/{dataset_id}"
    )

    return response.json()


# SEARCH DATASET

def search_dataset(keyword):

    response = requests.get(
        f"{BASE_URL}/search",
        params={"keyword": keyword}
    )

    if response.status_code == 200:
        return response.json()

    return []