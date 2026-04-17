import requests
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
import sqlite3
from datetime import datetime

data_url = "https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks"
table_attr = ['Name', 'MC_USD_Billion']
db_name = 'Banks.db'
table_name = 'Largest_banks'
csv_path = './Largest_banks_data.csv'
log_name = 'code_log.txt'

def log_progress(message):
    timestamp_format = '%Y-%h-%d-%H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    with open(log_name,'a') as f:
        f.write(timestamp + ', ' + message + '\n')

def extract(data_url,table_attr):
    page = requests.get(data_url).text
    data = BeautifulSoup(page,'html.parser')
    tables = data.find_all('tbody')
    rows = tables[0].find_all('tr')
    df = pd.DataFrame(columns = table_attr)
    count = 0

    for row in rows:
        if count < 10:
            col = row.find_all('td')
            if len(col) != 0:
                if col[1].find('a') is not None:
                    data_dict = {'Name': col[1].find_all('a')[1].contents[0],
                    'MC_USD_Billion' : np.round(float(col[2].text.strip()),2)}
                    df = pd.concat([df,pd.DataFrame(data_dict, index = [0])], ignore_index = True)
                    count += 1
        else: break

    return df

def transform(df, exchange_rate_name):
    rate_df = pd.read_csv(exchange_rate_name)
    rate_dict = rate_df.set_index('Currency').to_dict()['Rate']

    for currency, rate in rate_dict.items():
        df[f'MC_{currency}_Billion'] = np.round(df['MC_USD_Billion'] * rate, 2)

    return df

def load_to_csv(df, csv_path):
    df.to_csv(csv_path)

def load_to_db(df, sql_connection, table_name):
    df.to_sql(table_name,sql_connection,if_exists = 'replace', index = False)

def run_query(query_statement, sql_connection):
    print(query_statement)
    print(pd.read_sql(query_statement,sql_connection))
    log_progress(f"Query executed: {query_statement}\n")

if __name__ == '__main__':

    log_progress("Preliminaries complete. Initiating ETL process")

    dataframe = extract(data_url, table_attr)
    log_progress("Data extraction complete. Initiating Transformation process")

    dataframe = transform(dataframe, 'exchange_rate.csv')
    log_progress("Data transformation complete. Initiating Loading process")

    load_to_csv(dataframe, csv_path)
    log_progress("Data saved to CSV file")

    sql_connection = sqlite3.connect(db_name)
    log_progress("SQL Connection initiated")

    load_to_db(dataframe, sql_connection, table_name)
    log_progress("Data loaded to Database as a table, Executing queries")

    query_statement = f"SELECT * from {table_name}"
    run_query(query_statement, sql_connection)
    query_statement = f"SELECT AVG(MC_GBP_Billion) FROM {table_name}"
    run_query(query_statement, sql_connection)
    query_statement = f"SELECT Name from {table_name} LIMIT 5"
    run_query(query_statement, sql_connection)
    log_progress("Process Complete")

    sql_connection.close()
    log_progress("Server Connection closed")
