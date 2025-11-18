class HttpClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint, params=None):
        import requests
        url = f"{self.base_url}{endpoint}"
        response = requests.get(url, params=params)
        return response

    def post(self, endpoint, data=None, json=None):
        import requests
        url = f"{self.base_url}{endpoint}"
        response = requests.post(url, data=data, json=json)
        return response

    def put(self, endpoint, data=None):
        import requests
        url = f"{self.base_url}{endpoint}"
        response = requests.put(url, data=data)
        return response

    def delete(self, endpoint):
        import requests
        url = f"{self.base_url}{endpoint}"
        response = requests.delete(url)
        return response

    def head(self, endpoint):
        import requests
        url = f"{self.base_url}{endpoint}"
        response = requests.head(url)
        return response

    def options(self, endpoint):
        import requests
        url = f"{self.base_url}{endpoint}"
        response = requests.options(url)
        return response