# GitHub Organization Audit Script 🛠️

This Python automation script helps audit a GitHub organization by extracting repository settings, collaborators, and user activity. It enables automated monitoring of organizational changes, making it easier to identify discrepancies in user roles and repository configurations.

## Features

- Audits repository settings (e.g., privacy, issues, wikis, forks).
- Lists collaborators and their permissions per repository.
- Summarizes organization-level settings.
- Exports detailed reports to an Excel file for easy review.
- Useful for security audits and compliance checks.

## Prerequisites

- Python 3.10 installed on your system.

## For Ubuntu/Debian, you can install Python 3.10 as follows:

sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.10
sudo update-alternatives --install /usr/bin/python python /usr/bin/python3.10 1

## Required Python packages:

pip install PyGithub pandas openpyxl

## Setup and Run the script

Export your GitHub Personal Access Token (PAT):

export GITHUB_TOKEN="your_personal_access_token"

Make sure your token has the necessary permissions to access the organization and repositories.

## Configure your organization name:

Edit the script and set your organization name:

ORG_NAME = "your_org_name"

## Usage of this script

Run the script with Python 3.10

python3.10 github-details.py

## The script will generate an Excel report named: your_org_name_github_report.xlsx

This file contains multiple sheets with repository details, collaborators, and organization settings.

# Benefits

## Automate GitHub org audits to track repository configurations and user access.

## Quickly spot any unauthorized changes or permission discrepancies.

## Generate shareable, structured reports to improve team transparency and security posture.

## Feel free to contribute or raise issues if you find improvements or bugs. 🚀

# Happy auditing!