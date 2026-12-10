# Задание 1: Выполнить запрос POST

import requests


def test_create_pet():
    pet = {
        "name": "Charly",
        "photoUrls": [],
        "status": "available",
    }

    response = requests.post("https://petstore.swagger.io/v2/pet", json=pet)

    assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}"
    assert response.json()["name"] == pet["name"]

    # Задание 2: Выполнить запрос GET
    pet_id = response.json()["id"]
    get_response = requests.get(f"https://petstore.swagger.io/v2/pet/{pet_id}")

    assert get_response.status_code == 200, f"Ожидали 200, получили {get_response.status_code}"
    assert get_response.json()["id"] == pet_id
    assert get_response.json()["name"] == pet["name"]

    # Задание 3: Выполнить запрос PUT
    pet["id"] = pet_id
    pet["status"] = "sold"

    put_response = requests.put("https://petstore.swagger.io/v2/pet", json=pet)

    assert put_response.status_code == 200, f"Ожидали 200, получили {put_response.status_code}"
    assert put_response.json()["id"] == pet_id
    assert put_response.json()["status"] == "sold"

    # Задание 4: Выполнить запрос DELETE
    pet_url = f"https://petstore.swagger.io/v2/pet/{pet_id}"
    delete_response = requests.delete(pet_url)

    assert delete_response.status_code == 200, f"Ожидали 200, получили {delete_response.status_code}"

    get_after_delete = requests.get(pet_url)
    assert get_after_delete.status_code == 404, f"Ожидали 404, получили {get_after_delete.status_code}"
