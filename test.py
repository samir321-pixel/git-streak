import datetime

from github import Github

ACCESS_TOKEN = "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"
GITHUB_REPO = "test"
GIT_BRANCH = "master"
ENV = "DEV"


def upload_to_git(access_tocken, github_repo, git_branch, initial_file, folder_empl_in_git, commit):
    print('started job')
    g = Github(access_tocken)
    repo = g.get_user().get_repo(github_repo)
    all_files = []
    contents = repo.get_contents("")
    while contents:

        file_content = contents.pop(0)
        if file_content.type == "dir":
            contents.extend(repo.get_contents(file_content.path))
        else:
            file = file_content
            all_files.append(str(file).replace('ContentFile(path="', '').replace('")', ''))
    print('ok')
    with open(initial_file, 'r') as file:
        content = file.read()

    # Upload to github
    if folder_empl_in_git in all_files:
        contents = repo.get_contents(folder_empl_in_git)
        repo.update_file(contents.path, f"{commit}", content, contents.sha, branch=git_branch)
        return folder_empl_in_git + ' UPDATED'
    else:
        repo.create_file(folder_empl_in_git, f"{commit}", content, branch=git_branch)
        return folder_empl_in_git + ' CREATED'


upload_file = "test.py"
FOLDER_EMPL_IN_GIT = f"{datetime.datetime.now()}/deployment1/sam"
commit = "test"

import schedule
import time

print("Started")


def demo():
    print("Working fine ...")


schedule.every(1).minutes.do(
    upload_to_git(ACCESS_TOKEN, GITHUB_REPO, GIT_BRANCH, upload_file, FOLDER_EMPL_IN_GIT, commit))
while True:
    schedule.run_pending()
    time.sleep(1)
