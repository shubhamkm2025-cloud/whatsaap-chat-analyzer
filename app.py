import streamlit as st
import preprocessor , helper
import matplotlib.pyplot as plt
import seaborn as sns

st.sidebar.title("WhatsApp Chat Analyzer")

uploaded_file = st.sidebar.file_uploader("choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")

    df = preprocessor.preprocess(data)
        
#fetch unique users 
    user_list = df["user"].unique().tolist()
    user_list.remove("group_notification")
    user_list.sort()
    user_list.insert(0,"overall")

    selected_users = st.sidebar.selectbox("Show analysis wrt" , user_list)

    if st.sidebar.button("Show analysis"):

        num_messages ,words, num_media_messages, num_links = helper.fetch_stats(selected_users, df)


        st.title("Top Statistics")

        col1,col2,col3,col4 = st.columns(4)

        with col1:
            st.metric("Total Messages",num_messages)
        with col2:
            st.metric("Total Words",words)
        with col3:
            st.metric("Media shared" ,num_media_messages)

        with col3:
            st.metric("links shared" ,num_links)
        #timeline

        st.title('Monthly Timeline')
        timeline = helper.monthly_timeline(selected_users , df)
        fig,ax = plt.subplots()
        ax.plot(timeline['time'],timeline['message'],color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)


        st.title('Daily Timeline')

        daily_timeline = helper.daily_timeline(selected_users, df)

        fig, ax = plt.subplots()
        ax.plot(daily_timeline['only_date'], daily_timeline['message'])
        st.pyplot(fig)

        #activity map

        st.title('Activity Map')
        col1,col2 = st.columns(2)

        with col1:
            st.header("Most busy day")
            busy_day = helper.week_activity_map(selected_users , df)
            fig,ax = plt.subplots()
            ax.bar(busy_day.index, busy_day.values)
            st.pyplot(fig)

        with col2:
            st.header("Most busy month")
            busy_month = helper.month_activity_map(selected_users , df)
            fig,ax = plt.subplots()
            ax.bar(busy_month.index, busy_month.values, color = 'orange')
            st.pyplot(fig)

        st.title("Weekly Activity Map")

        

        user_heatmap = helper.activity_heatmap(selected_users, df)

        fig, ax = plt.subplots()

        sns.heatmap(user_heatmap, ax=ax)

        st.pyplot(fig)

        #fetching the buisiest users in the group (group level)
        if selected_users == 'overall':
            st.title('Most Busy Users')
            x , new_df= helper.most_busy_users(df)
            fig , ax = plt.subplots()

            col1 , col2 = st.columns(2)

            with col1:
                ax.bar(x.index, x.values , color = 'red')
                plt.xticks(rotation ='vertical')
                st.pyplot(fig)
            with col2:
                st.dataframe(new_df)

        st.title('WordCloud')
        df_wc = helper.create_wordcloud(selected_users , df )
        fig, ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)



        # most common words
        st.title('Most Common Word')
        most_common_word = helper.most_common_words(selected_users , df)

        st.dataframe(most_common_word)

        st.title('Most Common Emojis')
        emoji_df = helper.emoji_helper(selected_users , df)
        

        col1,col2 = st.columns(2)
        with col1:
            st.dataframe(emoji_df)
        with col2:
            fig,ax = plt.subplots()
            ax.pie(emoji_df[1],labels=emoji_df[0], autopct="%0.2f")
            st.pyplot(fig)
