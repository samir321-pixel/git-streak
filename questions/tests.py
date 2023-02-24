from datetime import datetime

from git import Repo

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
