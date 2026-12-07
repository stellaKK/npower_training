#%%
import pandas as pd

table_name = "main_table.csv"


#%% change column type to date_time
# input: dataframe, list of column names
def toDateTime(df, date_columns):
    for col in date_columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')
        print(f"Changed column: {col} to type <date_time>")

#check if start date and end date valid
def checkDayDiff(df, start_day, end_day):
    count = df[df[start_day] > df[end_day]].shape[0]
    if count == 0:
        print(f"Date columns for <{start_day}> & <{end_day}> are valid.")
    else:
        print(f"Error: {count} rows have a start date after the end date.")

#check duplicates
def checkDuplicate(df):
    duplicate_count = df.duplicated().sum()
    if duplicate_count.sum() == 0:
        print("No duplicates in the dataset.")
    else:
        print(f"{duplicate_count} duplicated rows are found:")
        print(df[df.duplicated(keep=False)])

#remove duplicates
def removeDuplicate(df):
    df_clean = df.drop_duplicates()
    print(f"{df.shape[0] - df_clean.shape[0]} duplicate rows removed.")
    return df_clean


# %%======================== Data Inspection ============================
def checkData(df):
    # check data types
    print("data types: ================================")
    print(df.dtypes)

    print(df.shape)
    print(df.describe())
    print(df.isnull().sum())

    checkDayDiff(df, 'start_day', 'stop_day')

    # check duplicate records and display them if any
    checkDuplicate(df)


# %%========================= fix data =============================
def fixData(df):
    # convert start_day and stop_day type => date
    date_columns = ['start_day', 'stop_day']
    toDateTime(df, date_columns)

    # remove duplicate rows
    new_df = removeDuplicate(df)

    # remove rows that have day_mean_wind_speed = 999.9
    new_df = new_df[new_df['day_mean_wind_speed'] != 999.9]
    return new_df


#%%========================== export data ===============================
def exportData(df):
    df.to_csv('dashboard_data.csv', index=False)


#%% load dataset and preview
df = pd.read_csv(table_name)
print(df.head())
#%%
checkData(df)

#%% 'day_mean_wind_speed' column has 20913 rows of value 999.9 => it's 0.9% of the dataset
df['day_mean_wind_speed'].value_counts(normalize=True)


#%%
clean_data = fixData(df)

#%%
clean_data.dtypes


# %%
exportData(clean_data)
# %%
