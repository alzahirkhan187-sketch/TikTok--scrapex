import requests

def get_tiktok_data(username):
    url = f"https://api.tiktok.com/user/info?username={username}"
    response = requests.get(url)
    return response.json()

if __name__ == "__main__":
    user = input("Enter TikTok username: ")
    data = get_tiktok_data(user)
    print(data)
