#!/usr/bin/env bash

# Store open pull requests
open_pr=$(gh pr list)

# If $PR empty than print "No open PR"
if [[ -z $open_pr ]]; then
    echo 'No open pull requests'
else
    echo "$open_pr"
    read -r -p 'Enter PR number: ' pr_number
    
    echo "Viewing Pull Request #$pr_number"
    gh pr view $pr_number
    echo "Do you want to merge $pr_number? [y]"
    read -r pr_choice
    pr_choice=${pr_choice:-y}
    if [[ $pr_choice != 'y' ]]; then
        echo "Not merging pull request $pr_number at this time!"
        exit 0
    else
        gh pr merge $pr_number --merge --delete-branch
        git pull
        echo "Pull Request $pr_number has been merged and pulled to the local folder"
        echo "Goodbye"
    fi
fi
