import httpx

def get():
    response = httpx.get("https://httpbin.org/get", params={"limit": 1, "category": 2})
    data = response.json()
    print(data.get("args", {}), response.status_code, response.headers.get("Content-Type"))
get()

def post():
    response = httpx.post("https://httpbin.org/post", json={"id": 0, "name": "Igor"}, headers={"Authorization": "Bearer my-secret-token"})
    data = response.json()
    print(data,  response.status_code)
post()

def test_status_code(code: int):
    return f"https://httpbin.org/status/{code}"
for i in [400, 500]:
    try:

        response = httpx.get(test_status_code(i), timeout=2)
        response.raise_for_status()
    except httpx.HTTPStatusError as error:
        code = error.response.status_code
        if 400<=code<500:
            print("Ошибка на стороне клиента")
        else:
            print("Проблемы стороне сервера")
    
    

    