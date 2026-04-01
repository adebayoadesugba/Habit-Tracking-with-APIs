import requests
from datetime import datetime
TOKEN = "your_token_here"
USERNAME = "your_username_here"

user_parameters = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}


response = requests.post(url="https://pixe.la/v1/users", json=user_parameters)


graph_parameters = {
    "id": "graph1",
    "name": "Coding Graph",
    "unit": "hours",
    "type": "int",
    "color": "sora"
    }
# print(response.text)

graph_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs"

headers = {
    "X-USER-TOKEN": TOKEN
}


# response = requests.post(url=graph_endpoint, json=graph_parameters, headers=headers)

# print(response.text)


## POST PIXEL
today = datetime.now()
print(today.strftime("%Y%m%d"))


post_pixel_parameters = {
    "date": today.strftime("%Y%m%d"),
    "quantity": input("How many hours did you code today? ")
}


# post_pixel_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs/graph1"
# response = requests.post(url=post_pixel_endpoint, json=post_pixel_parameters, headers=headers)
# print(response.text)


## UPDATE PIXEL
update_pixel_parameters = {
    "quantity": "3"
}

# update_pixel_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs/graph1/20260321"
# response = requests.put(url=update_pixel_endpoint, json=update_pixel_parameters, headers=headers)
# print(response.text)




## ## DELETE PIXEL
delete_pixel_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs/graph1/20260321"
response = requests.delete(url=delete_pixel_endpoint, headers=headers)
print(response.text)