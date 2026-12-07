import requests

def api_post(data):
    response = requests.post(f"https://jsonplaceholder.typicode.com/posts",json=data)
    return response

def main():
    data = {"title": "test", "body": "test post", "userId": 1}
    api = api_post(data)
    status_code = api.status_code
    response_msg = api.json()
    print(status_code, response_msg)

if __name__ == "__main__":
    main()