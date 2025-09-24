from github import Github
from github import Auth
import os
import pandas as pd

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
if not GITHUB_TOKEN:
    raise Exception("Please set the GITHUB_TOKEN environment variable.")

ORG_NAME = "your_org_name"
auth = Auth.Token(GITHUB_TOKEN)

g = Github(auth=auth)

def get_org_settings(org):
    settings = {
        "Name": org.login,
        "Description": org.description,
        "Blog": org.blog,
        "Location": org.location,
        "Email": org.email,
        "Company": org.company,
        "Created At": org.created_at.replace(tzinfo=None),
        "Updated At": org.updated_at.replace(tzinfo=None),
        "Public repos": org.public_repos,
        "Total private repos": org.total_private_repos,
        "Owned private repos": org.owned_private_repos,
        "Disk usage (MB)": org.disk_usage,
        "Members count": org.get_members().totalCount,
        "Billing email": org.billing_email,
        "Plan": org.plan.name if org.plan else None,
    }
    return pd.DataFrame([settings])

def main():
    # Try get org or user
    try:
        org = g.get_organization(ORG_NAME)
        repos = org.get_repos()
        is_org = True
    except Exception:
        user = g.get_user(ORG_NAME)
        repos = user.get_repos()
        is_org = False

    repo_data = []
    collaborator_data = []

    for repo in repos:
        repo_info = {
            "Repo Name": repo.name,
            "Private": repo.private,
            "Default Branch": repo.default_branch,
            "Has Issues": repo.has_issues,
            "Has Wiki": repo.has_wiki,
            "Is Fork": repo.fork,
            "Created At": repo.created_at.replace(tzinfo=None),
            "Updated At": repo.updated_at.replace(tzinfo=None),
        }
        repo_data.append(repo_info)

        # collaborators
        try:
            collaborators = repo.get_collaborators()
            for collab in collaborators:
                perm = repo.get_collaborator_permission(collab)
                collaborator_data.append({
                    "Repo Name": repo.name,
                    "Collaborator": collab.login,
                    "Permission": perm
                })
        except Exception as e:
            # Could happen if you don't have permission to list collaborators
            collaborator_data.append({
                "Repo Name": repo.name,
                "Collaborator": "N/A",
                "Permission": "N/A"
            })

    df_repos = pd.DataFrame(repo_data)
    df_collabs = pd.DataFrame(collaborator_data)

    # Save to Excel with multiple sheets
    excel_filename = f"{ORG_NAME}_github_report.xlsx"
    with pd.ExcelWriter(excel_filename, engine='openpyxl') as writer:
        df_repos.to_excel(writer, sheet_name="Repositories", index=False)
        df_collabs.to_excel(writer, sheet_name="Collaborators", index=False)

        if is_org:
            df_org = get_org_settings(org)
            df_org.to_excel(writer, sheet_name="Organization Settings", index=False)

    print(f"Data exported to {excel_filename}")

if __name__ == "__main__":
    main()
