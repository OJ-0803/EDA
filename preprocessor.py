import pandas as pd



# Creating the summer olympic data
def preprocess(df,region_df):
    # Summer Olympics 
    df = df[df['Season']=='Summer']
    # merge the region df
    df = df.merge(region_df,on='NOC',how='left')
    # drop duplicates
    df.drop_duplicates(inplace=True)
    # one hot encoding
    df = pd.concat([df,pd.get_dummies(df['Medal'],dtype='int')],axis = 1)
    
    return df