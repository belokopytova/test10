import requests

response = requests.post("http://localhost:8000/v1/todo", json={"title": "todo_3"})
print(response.text)
print(response.status_code)


# response = requests.get('http://localhost:8000/v1/todo/', params={"title": "todo_1", "important": False})
#
# print(response.text)
# print(response.status_code)

# response = requests.patch('http://localhost:8000/v1/todo/1',
#                         json={"title": "todo_new"})
# print(response.text)
# print(response.status_code)
#
# response = requests.get('http://localhost:8000/v1/todo/1',)
#
# print(response.text)
# print(response.status_code)

# response = requests.delete('http://localhost:8000/v1/todo/1')
# print(response.text)
# print(response.status_code)
#
# response = requests.get('http://localhost:8000/v1/todo/1',)
#
# print(response.text)
# print(response.status_code)
