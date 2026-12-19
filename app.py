import streamlit as st
import pandas as pd 
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt   
import preprocessor,helper 
import plotly.express as px

st.set_page_config(layout="wide")
# Step 1: Apply global dashboard styling
# Step 1: Style section headings
st.markdown("""
<style>
h2 {
    font-size: 24px !important;
    font-weight: 650 !important;
    color: #263445 !important;
    border-bottom: 2px solid #e2e8f0;
    padding-bottom: 10px;
    margin-bottom: 25px;
}
</style>
""", unsafe_allow_html=True)

import gdown

@st.cache_data
def load_data():

    gdown.download(
        id='1wROtRlllofrA2SlLfBXrnksO1RWppx4T',
        output='athlete_events.csv',
        quiet=True
    )

    gdown.download(
        id='1Jcb-IsCgQAP1rgGzJw1LkgKgnXstK90-',
        output='noc_regions.csv',
        quiet=True
    )

    df = pd.read_csv('athlete_events.csv')
    region_df = pd.read_csv('noc_regions.csv')

    return df, region_df

df, region_df = load_data()

df = preprocessor.preprocess(df,region_df)
st.sidebar.title('Olympics Analysis')

# Creating  a sidebar
user_menu = st.sidebar.radio(
    'Select an Option',
    ('Medal Tally','Overall Analysis','Country-Wise Analysis','Athlete wise Analysis') # pass the tuple
)


if user_menu=='Medal Tally':
    
    st.sidebar.header('Medal Tally')
    year,country = helper.country_year_list(df)
    selected_year = st.sidebar.selectbox('Select Year' , year)
    selected_country = st.sidebar.selectbox('Select Country' , country)
    
    # medal_tally = helper.medal_tally(df)
    # st.table(medal_tally)  # Printing the dataframe over the website

    
    medal_tally = helper.fetch_medal_tally(df,year=selected_year,country=selected_country)
    if selected_year=='Overall' and selected_country=='Overall':
        st.title('Overall Tally')
    if selected_year!='Overall' and selected_country=='Overall':
        st.title('Medal tally in '+str(selected_year)+' Olympics')
    if selected_year=='Overall' and selected_country!='Overall':
        st.title('Overall '+selected_country+" Perfromance")
    if selected_year!='Overall' and selected_country!='Overall':
        st.title(selected_country+" performance in "+str(selected_year))
    st.table(medal_tally)
    
    
if user_menu == 'Overall Analysis':
    editions = df['Year'].unique().shape[0]-1
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    athletes  = df['Name'].unique().shape[0]
    nations = df['region'].unique().shape[0]
    
    
    st.title('1. Top Statistics')
    col1,col2,col3  = st.columns(3)
    with col1:
        st.header('Editions')
        st.title(editions)
    with col2:
        st.header('Cities')
        st.title(cities)
    with col3:
        st.header('Sports')
        st.title(sports)
        
    col1,col2,col3  = st.columns(3)
    with col1:
        st.header('Events')
        st.title(events)
    with col3:
        st.header('Athelets')
        st.title(athletes)
    with col2:
        st.header('Nations')
        st.title(nations)
        
        
    nation_over_time  = helper.data_over_time(df,col='region')
    fig = px.line(nation_over_time,x='Year',y='region',labels = {'region':'Participation'})
    st.title('2. Participation nation : 1896-2016 ')
    st.plotly_chart(fig)
    
    event_over_time  = helper.data_over_time(df,col='Event')
    fig = px.line(event_over_time,x='Year',y='Event',labels={'Events':'Total Events'})
    st.title('3. Number of Events : 1896-2016 ')
    st.plotly_chart(fig)
    
    atheletes_over_time  = helper.data_over_time(df,col='Name')
    fig = px.line(atheletes_over_time,x='Year',y='Name',labels={
        'Name':'Athelets'
    })
    st.title('4. Number of Atheletes : 1896-2016 ')
    st.plotly_chart(fig)
    
    
    st.title('Number of Events over time - Every Sport')
    fig,ax = plt.subplots(figsize = (20,20))
    pivot_table_tally = df.drop_duplicates(['Year','Sport','Event'])
    pivot = pivot_table_tally.pivot_table(index='Sport',columns='Year',values='Event', aggfunc='count').fillna(0).astype(int)
    
    ax = sns.heatmap(pivot,cmap='viridis',annot=True,fmt='d')
    st.pyplot(fig)
    
    
    
    st.title('Most Successful Athlete : ')
    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0,'Overall')
    
    
    selected_sport = st.selectbox('Select a Sport : ',sport_list)
    x = helper.most_successful(df,selected_sport)
    st.table(x)
    
if user_menu == 'Country-Wise Analysis':
    
    
    country_list = df['region'].dropna().unique().tolist()
    country_list.sort()
    
    st.sidebar.title('Country-Wise Analysis')
    selected_country = st.sidebar.selectbox('Select a Country',country_list)
    st.title(selected_country+" Medal Tally ")

    country_df = helper.country_medal(df,country=selected_country)
    fig = px.line(country_df,x='Year',y='Medal')
       
    st.plotly_chart(fig, use_container_width=True)
    
    
    # Heatmap - country and its medal tally :
    st.title(selected_country+" : Performance in each Sports")
    pt = helper.heatmap_country_medals(df,country=selected_country)
    
    if pt.empty:
        st.warning('No participation for this country')
    else:
        fig,ax = plt.subplots(figsize = (12,12))
        ax = sns.heatmap(pt,annot=True,linewidths=0.5,linecolor='white')
        
        st.pyplot(fig)
    
    st.title('Top 10 Athelets - '+selected_country)
    top10_df = helper.most_successful_country(df,selected_country)
    st.table(top10_df)
    
    
if user_menu=='Athlete wise Analysis':
    import plotly.graph_objects as go
    from scipy.stats import gaussian_kde
    import numpy as np

    athlete_df = df.drop_duplicates(subset=['Name','region'])
    temp_df = athlete_df.dropna(subset=['Age']).copy()

# Step 2: Create medal category
    temp_df['Medal_Category'] = temp_df['Medal'].fillna('No Medal')

# Step 3: Create interactive KDE plot
    fig = go.Figure()

    for category in temp_df['Medal_Category'].unique():
        ages = temp_df.loc[temp_df['Medal_Category'] == category, 'Age']

        kde = gaussian_kde(ages)
        x = np.linspace(ages.min(), ages.max(), 300)

        fig.add_trace(go.Scatter(
            x=x,
            y=kde(x),
            mode='lines',
            name=category
        ))

    st.title('Age Distribution - Medal')
    fig.update_layout(
    xaxis_title='Athlete Age',
    yaxis_title='Density',
    template='plotly_white'
    )

    st.plotly_chart(fig, use_container_width=True) 
    
    
    
    
    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, 'Overall')

    
    st.title("Height vs Weight - Medal Distribution")

    selected_sport = st.selectbox('Select a sport', sport_list)

    temp_df = helper.height_weight(df, selected_sport)

# Check availability of height and weight data
    plot_df = temp_df.dropna(subset=['Height', 'Weight'])

    if plot_df.empty:
        st.info(f"No height and weight data available for   {selected_sport}.")
    else:
        fig, ax = plt.subplots()

        sns.scatterplot(
            data=plot_df,
            x='Weight',
            y='Height',
            hue='Medal',
            style='Sex',
            ax=ax)

        st.pyplot(fig)

    
    st.title('Male - Female participation 1890-2016')
    final = helper.male_female(df)
    fig = px.line(final,x='Year',y=['Male','Female'])
    
    st.plotly_chart(fig)
    
    
    
    
    
    
    
