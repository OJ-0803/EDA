def medal_tally(df):
    medal_tally = df.drop_duplicates(subset=[ 'Team','NOC','Games','Year', 'City', 'Sport', 'Event', 'Medal'])
    
    medal_tally  = medal_tally.groupby(by='region')[['Gold','Silver','Bronze']].sum().sort_values(by=['Gold','Silver','Bronze'],ascending=False).reset_index()
    
    
    medal_tally['Total'] = medal_tally['Gold'] + medal_tally['Silver'] + medal_tally['Bronze']
    
    
    
    return medal_tally


def country_year_list(df):
    year = df['Year'].unique().tolist()
    year.sort()
    year.insert(0,'Overall')
    
    country = df['region'].dropna().unique().tolist()
    country.sort()
    country.insert(0,'Overall')
    
    return year, country

def fetch_medal_tally(df,year,country):
    medal_df = df.drop_duplicates(subset=[ 'Team','NOC','Games','Year', 'City', 'Sport', 'Event', 'Medal'])
    
    flag=0
    if year=='Overall' and country=='Overall':
        temp_df = medal_df
    if year=='Overall' and country!='Overall':
        flag = 1
        temp_df = medal_df[medal_df['region']==country]
    if year!='Overall' and country=='Overall':
        temp_df = medal_df[medal_df['Year']==int(year)]
    if year!='Overall' and country!='Overall':
        temp_df = medal_df[(medal_df['Year']==year) & (medal_df['region']==country)]
        
    if flag == 1 :
        x = temp_df.groupby(by='Year')[['Gold','Silver','Bronze']].sum().sort_values(by='Year',ascending = True).reset_index()
    else:
        x = temp_df.groupby(by='region')[['Gold','Silver','Bronze']].sum().sort_values(by=['Gold','Silver','Bronze'],ascending = False).reset_index()
        
    x['Total'] = x['Gold'] + x['Silver'] + x['Bronze']
    
    return x
        
        
def data_over_time(df,col):
    
    nation_df  = df.drop_duplicates(['Year',col])
    year_participation_df = nation_df.groupby(by='Year')[col].count().reset_index()
    
    
    return year_participation_df

def most_successful(df,sport):
    temp_df = df.dropna(subset='Medal')

    
    
    if sport!='Overall':
        temp_df = temp_df[temp_df['Sport']== sport] 
    Individual_record = temp_df['Name'].value_counts().reset_index()
    Individual_record = Individual_record.head(20).merge(df,on='Name',how='left')
    
    
    x = Individual_record[['Name','count','Sport','region']].drop_duplicates('Name')
    x.rename(columns={'count':'Total Medal','region':'Region'},inplace=True)
    
    return x

        
def country_medal(df,country):
    temp_df  = df.dropna(subset=['Medal'])
    temp_df = temp_df.drop_duplicates(subset=[ 'Team','NOC','Games','Year', 'City', 'Sport', 'Event', 'Medal'])
    
    country_df = temp_df[temp_df['region']==country]
    medal_country = country_df.groupby(by='Year')['Medal'].count().reset_index()
    
    return medal_country


def heatmap_country_medals(df,country):
    temp_df  = df.dropna(subset=['Medal'])
    temp_df = temp_df.drop_duplicates(subset=[ 'Team','NOC','Games','Year', 'City', 'Sport', 'Event', 'Medal'])
        
    country_df = temp_df[temp_df['region']==country]
    x = country_df.pivot_table(index='Sport',columns='Year',values='Medal',aggfunc='count').fillna(0).astype('int')
    
    return x
    
def most_successful_country(df,country):
    temp_df = df.dropna(subset='Medal')
    temp_df = temp_df[temp_df['region']== country] 
    Individual_record = temp_df['Name'].value_counts().reset_index()
    Individual_record = Individual_record.head(10).merge(df,on='Name',how='left')
    
    
    x = Individual_record[['Name','count','Sport']].drop_duplicates('Name')
    x.rename(columns={'count':'Total Medal'},inplace=True)
    
    return x
        
def height_weight(df,sport):
    athlete_df = df.drop_duplicates(subset=['Name','region'])
    athlete_df['Medal'].fillna('No Medal',inplace=True)
    
    if sport!='Overall':
        temp_df  = athlete_df[athlete_df['Sport']==sport]
        return temp_df
    else:
        temp_df = athlete_df.copy()
    
    return temp_df
    
    
def male_female(df):
    athlete_df = df.drop_duplicates(subset=['Name','region'])
    men = athlete_df[athlete_df['Sex']=='M'].groupby(by='Year')['Sex'].count().reset_index()
    female = athlete_df[athlete_df['Sex']=='F'].groupby(by='Year')['Sex'].count().reset_index()
    
    final = men.merge(female, on='Year',how='left')
    final.rename(columns={'Sex_x':'Male','Sex_y':'Female'},inplace=True)
    
    final.fillna(0,inplace=True)
    
    
    return final