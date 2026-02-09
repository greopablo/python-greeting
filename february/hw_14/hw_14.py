import requests, time, json


class GitHubAPI:
    BASE_URL = "http://api.github.com"

    def __init__(self):
        self.session = requests.Session()

    def make_request(self, endpoint):
        url = f"https://api.github.com{endpoint}"

        try:
            response = requests.get(url)

            if response.status_code == 200:
                return response.json()
            else:
                return None

        except Exception:
            return None

    def get_user_info(self, username):
        endpoint = f"/users/{username}"

        return self.make_request(endpoint)

    def get_repo_info(self, owner, repo_name):
        endpoint = f"/repos/{owner}/{repo_name}"

        return self.make_request(endpoint)


if __name__ == "__main__":
    gh = GitHubAPI()

    user_info = gh.get_user_info("torvalds")
    if user_info:
        print(
            f"\nПоьльзователь: {user_info['login']},"
            f" Имя: {user_info.get('name', 'не указано')}"
        )

    repo_info = gh.get_repo_info("torvalds", "linux")
    if repo_info:
        print(
            f"Репозиторий: {repo_info['name']}, "
            f"Описание: {repo_info.get('description', 'нет описания\n')}"
        )
