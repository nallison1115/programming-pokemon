gh auth login          # one time only: pick GitHub.com, HTTPS, log in with browser
gh pr list             # see open PRs (you should see #11)
gh pr view 11          # read it first
gh pr merge 11 --merge --delete-branch
git pull               # bring the merged Trainer Card down to your machine