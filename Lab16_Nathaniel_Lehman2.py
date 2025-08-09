import requests
import plotly.express as px

url='https://api.github.com/search/repositories'
url += '?q=language:javascript+sort:stars+stars:>10000'

headers = {'Accept': "application/vnd.github.v3+json"}
response = requests.get(url,headers=headers)
print(f'Status Code: {response.status_code}')
response_dict = response.json()

print(f'Total Repo: {response_dict['total_count']}')
print(f'Complete Results: {not response_dict['incomplete_results']}')

repo_dicts = response_dict['items']
print(f'Repositories returned: {len(repo_dicts)}')

# Pulls up all of the keys in the repo
   # for repo_dict in repo_dicts:
    #    print(f'Total Keys: {len(repo_dict)}')
    #    for key in sorted(repo_dict.keys()):
       #     print(key)
repo_links, stars, hover_texts = [],[],[]
for repo_dict in repo_dicts:
    repo_name = (repo_dict['name'])
    repo_url = repo_dict['html_url']
    repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
    repo_links.append(repo_link)
    stars.append(repo_dict['stargazers_count'])
    owner = repo_dict['owner']['login']
    description = repo_dict['description']
    hover_text = f"{owner}<br>{description}"
    hover_texts.append(hover_text)

title = "Most Starred JavaScript Repos on Github"
labels = {'x': 'Repository', 'y': 'Stars'}
fig = px.bar(x=repo_links, y=stars, hover_name=hover_texts, title=title, labels=labels)
fig.show()
    