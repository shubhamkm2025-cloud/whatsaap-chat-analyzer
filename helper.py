from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd 
from collections import Counter
import emoji


extract = URLExtract()

def fetch_stats(selected_users, df):

    if selected_users == 'overall':
        # fetching no of messages
        num_messages = df.shape[0]

        # no of words
        words = []
        for message in df['message']:
            words.extend(message.split())

        # fetch number of media messages
        num_media_messages = df[
            df['message'] == '<Media omitted>\n'].shape[0]

        links = []
        for message in df['message']:
                    links.extend(extract.find_urls(message))

        return num_messages, len(words), num_media_messages,len(links)

    else:
        new_df = df[df['user'] == selected_users]

        # fetching no of messages
        num_messages = new_df.shape[0]

        # no of words
        words = []
        for message in new_df['message']:
            words.extend(message.split())

        # fetch number of media messages
        num_media_messages = new_df[
            new_df['message'] == '<Media omitted>\n'].shape[0]
        links = []
        for message in new_df['message']:
            links.extend(extract.find_urls(message))
        return num_messages, len(words), num_media_messages,len(links)
        
def most_busy_users(df):
     x = df['user'].value_counts().head()
    
     df = round((df['user'].value_counts()/ df.shape[0]) * 100, 2).reset_index().rename(
         columns = {'index': 'name','user': 'members'})
    
     return x ,df 

def create_wordcloud(selected_user,df):
     if selected_user !='overall':
       df = df[df['user'] == selected_user]

     wc = WordCloud(width = 500, height = 500, min_font_size = 10 , background_color ='white')
     df_wc = wc.generate(df['message'].str.cat(sep=" "))
     return df_wc


def most_common_words(selected_users, df):
    f = open('stop_hinglish.txt', 'r')
    stop_words = set(f.read().split())

    if selected_users != 'overall':
        df = df[df['user'] == selected_users]

    temp = df[df['user'] != 'group_notification']
    temp = temp[temp['message'] != '<Media omitted>']

    words = []

    for message in temp['message']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)

    most_common_word = pd.DataFrame(
        Counter(words).most_common(20),
        columns=['Word', 'Frequency']
    )
    return most_common_word

def emoji_helper(selected_users,df):
    if selected_users  != 'overall':
          df = df[df['user'] == selected_users]

    emojis = []
    for message in df['message']:
         emojis.extend([c for c in message if c in emoji.EMOJI_DATA])
    emoji_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))
    return emoji_df


def monthly_timeline(selected_users , df):
     if selected_users != 'overall':
          df = df[df['user'] == selected_users]

     timeline = df.groupby(['year', 'month_num', 'month']).count()['message'].reset_index()

     time =[]
     for i in range(timeline.shape[0]):
          time.append(timeline['month'][i] + "-" + str(timeline['year'][i]))
     timeline['time'] = time
     return timeline

def daily_timeline(selected_users, df):
    if selected_users != 'overall':
        df = df[df['user'] == selected_users]


    daily_timeline = df.groupby(['only_date']).count()['message'].reset_index()
          
    

    return daily_timeline

def week_activity_map(selected_users , df):
    if selected_users != 'overall':
       df = df[df['user']== selected_users]
    return df['day_name'].value_counts()

def month_activity_map(selected_users , df):
    if selected_users != 'overall':
       df = df[df['user']== selected_users]
    return df['month'].value_counts()

def activity_heatmap(selected_user, df):

    if selected_user != 'overall':
        df = df[df['user'] == selected_user]

    user_heatmap = df.pivot_table(
        index='day_name',
        columns='period',
        values='message',
        aggfunc='count'
    ).fillna(0)

    return user_heatmap
