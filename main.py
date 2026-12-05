import requests


def ambil_user(username):
    url = f"https://api.github.com/users/{username}"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None


def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None


def tampilkan_profil(data):
    print("Login       :", data.get("login"))
    print("Name        :", data.get("name"))
    print("Public Repos:", data.get("public_repos"))
    print("Followers   :", data.get("followers"))
    print("Following   :", data.get("following"))
    print("Created At  :", data.get("created_at"))


username = input("Masukkan username GitHub: ")
user = ambil_user(username)

if user is None:
    print("User tidak ditemukan.")
else:
    tampilkan_profil(user)
    repos = ambil_repo(username)
    if repos is not None:
        print("\n5 Repository Pertama:")
        for repo in repos[:5]:
            print(f"- {repo.get('name')} ({repo.get('language')})")
