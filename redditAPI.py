import praw
import pandas as pd
from datetime import datetime
import csv
reddit = praw.Reddit(
    client_id='tI3NofvsHOLKUw9fE1Ppqw',
    client_secret='-fwr_Xa94tZAgj5Bs3aRiG3uuc-gTA',
    user_agent= 'API by /u/saif'

)
keyword= 'technology'
subreddit= ['ArtificialInteligence', 'computerscience', 'electronics']
limit_per_sub = 45
posts_data= []
for sub in subreddit:
    subreddit = reddit.subreddit(sub)
    print('sub sub ')
    for post in subreddit.search(keyword, sort= "new",limit=limit_per_sub):
      print('post')
      user_id = post.author.name if post.author else "deleted"
      post_content = f'{post.title}  {post.selftext}'
      keyword_found = keyword.lower() in post_content.lower()
      post.comments.replace_more(limit=None)
      num_replies= len(post.comments.list())
      posts_data.append({
          "post_ID": post.id,
          'Title': post.title,
          'Content': post_content,
          'Author': user_id,
          'Date': datetime.fromtimestamp(post.created_utc).strftime('%Y-%m-%d %H:%M:%S'),
          'Num_Comments': post.num_comments,
          'URL': post.url,
          'Num_Replies': num_replies,
          'Keyword_Found': keyword_found,
          'Subreddit': sub

          })
df = pd.DataFrame(posts_data)
df.to_csv('reddit_topic_posts.csv', index=False, quoting=csv.QUOTE_ALL)
print('finish')