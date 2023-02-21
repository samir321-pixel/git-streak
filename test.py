import datetime, time, schedule

from github import Github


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


def exec():
    txt = datetime.datetime.now()
    x = str(txt).replace(":", "-")
    upload_file = "test.py"
    FOLDER_EMPL_IN_GIT = f"{x}/daily/sam"
    commit = "test"
    # ACCESS_TOKEN = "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"
    ACCESS_TOKEN = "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"
    GITHUB_REPO = "test"
    GIT_BRANCH = "master"
    upload_to_git(ACCESS_TOKEN, GITHUB_REPO, GIT_BRANCH, upload_file, FOLDER_EMPL_IN_GIT, commit)


for i in range(0, 1):
    while True:
        try:
            schedule.every(21600).minutes.do(exec())
        except Exception as e:
            print("check error", e, 'break')
            time.sleep(10)
            continue
        break
