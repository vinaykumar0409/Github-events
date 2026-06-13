import sqlite3


conn = sqlite3.connect("data/github_analytics.db")
print("Connected to DB")

cursor = conn.cursor()
# Top 10 repositories by activity

query = "select repo_name, count(1) as event_count from github_events group by repo_name order by event_count desc limit 10;"
top_repos = cursor.execute(query)
print("Top 10 repositories by activity:")
res = top_repos.fetchall()
print(*res, sep='\n')
print()



# Top 10 contributors

query = "select actor_login, count(1) as event_count from github_events where type='PushEvent' group by actor_login order by event_count desc limit 10;"
top_contributors = cursor.execute(query)
print("Top 10 contributors:")
res = top_contributors.fetchall()
print(*res, sep='\n')
print()

# Activity count by day

query = "select date(created_at), type, count(1) as activity_count from github_events group by date(created_at), type order by date(created_at);"
activity_count = cursor.execute(query)
print("Activity count by day:")
res = activity_count.fetchall()
print(*res, sep='\n')

cursor.close()
conn.close()