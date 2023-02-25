import os, datetime
from github import Github

ACCESS_TOKEN = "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"
GITHUB_REPO = "test"
GIT_BRANCH = "master"
ENV = "TEST"


def upload_to_git(commit):
    g = Github(ACCESS_TOKEN)
    date = datetime.datetime.now()
    x = date.strftime("%H-%M")
    repo = g.get_user().get_repo(GITHUB_REPO)
    all_files = []
    contents = repo.get_contents("")

    while contents:
        file_content = contents.pop(0)
        if file_content.type == "dir":
            contents.extend(repo.get_contents(file_content.path))
        else:
            file = file_content
            all_files.append(str(file).replace('ContentFile(path="', '').replace('")', ''))
    f = open("text.txt", "w")
    f.write("testing")
    f.close()
    with open('text.txt', 'r') as file:
        content = file.read()
    # FOLDER_EMPL_IN_GIT = f"{ENV}/{datetime.date.today()}/{x}/test.txt"
    # # Upload to github
    # if FOLDER_EMPL_IN_GIT in all_files:
    #     contents = repo.get_contents(FOLDER_EMPL_IN_GIT)
    #     repo.update_file(contents.path, f"{commit}", content, contents.sha, branch=GIT_BRANCH)
    #     return FOLDER_EMPL_IN_GIT + ' UPDATED'
    # else:
    #     repo.create_file(FOLDER_EMPL_IN_GIT, f"{commit}", content, branch=GIT_BRANCH)
    #     return FOLDER_EMPL_IN_GIT + ' CREATED'
