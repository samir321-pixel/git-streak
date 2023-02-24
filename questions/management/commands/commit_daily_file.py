from datetime import datetime

from django.core.management.base import BaseCommand
import os, git, requests

from git import Repo
from github import Github


class Command(BaseCommand):
    def handle(self, *args, **options):
        file_path = 'file.txt'
        repo_path = 'https://github.com/samir321-pixel/git-streak.git'
        git_token = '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'

        # create or open the file and write the current date/time to it
        with open(file_path, 'a') as f:
            f.write('\n' + datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

        # create a Git Repo object
        repo = Repo(repo_path)
        print(repo)
        # add the file and commit the changes
        repo.index.add([file_path])
        repo.index.commit('Committing daily file')

        # push the changes to the remote repository
        origin = repo.remote(name='origin')
        origin.push()

        cron_job_url = os.environ.get('CRON_JOB_URL')
        if cron_job_url:
            response = requests.get(cron_job_url)
            if response.status_code != 200:
                print('not ok')
                self.stderr.write(f'Failed to trigger cron job: {response.status_code}')
        # # Generate the daily txt file
        # txt = datetime.now()
        # x = str(txt).replace(":", "-")
        # upload_file = "./views.py"
        # FOLDER_EMPL_IN_GIT = f"{x}/new/sam"
        # commit = "test"
        # no_expire = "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"
        # GITHUB_REPO = "test"
        # GIT_BRANCH = "master"
        # upload_to_git(no_expire, GITHUB_REPO, GIT_BRANCH, upload_file, FOLDER_EMPL_IN_GIT, commit)


def upload_to_git(access_tocken, github_repo, git_branch, initial_file, folder_empl_in_git, commit):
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

    file = open("sam.txt", "w")
    file.write("Hello There\n")
    file.close()
    with open("sam.txt", 'r') as file:
        content = file.read()
    # Upload to github
    if folder_empl_in_git in all_files:
        contents = repo.get_contents(folder_empl_in_git)
        repo.update_file(contents.path, f"{commit}", content, contents.sha, branch=git_branch)
        return folder_empl_in_git + ' UPDATED'
    else:
        repo.create_file(folder_empl_in_git, f"{commit}", content, branch=git_branch)
        return folder_empl_in_git + ' CREATED'
