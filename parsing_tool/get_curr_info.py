import requests
import xml.etree.ElementTree as ET
from datetime import datetime, date
import calendar
from parsing_tool.db_connection_sync import connect 


def open_connection():
    try:
        connection = connect()
        return connection
        
    except Exception as ex:
            print("Error: ", ex)
   
def insert(connection, query, data):
    with connection.cursor() as cursor:
        cursor.execute(query , data)
        connection.commit()

def close_connection(connection):
    if connection:
        connection.close()
        print("Connection Closed") 

def get_day_data(connection, d: date | None = None):
    api_date = d.strftime("%d/%m/%Y")
    link = f"http://www.cbr.ru/scripts/XML_daily.asp?date_req={api_date}"

    resp = requests.get(link)
    resp.raise_for_status()
    root = ET.fromstring(resp.content)

    date_value = root.attrib.get("Date")
    db_date = datetime.strptime(date_value, "%d.%m.%Y").date().isoformat()

    

    for curr in root.findall("Valute"):
        currency_num = curr.findtext("NumCode")
        rate = curr.findtext("VunitRate")
        rate = float(rate.replace(",", "."))
        unit = curr.findtext("Nominal")
        insert_q = """ 
            insert into currency_cost (currency_num,unit,rate,date)
            values (%s,%s,%s,%s) 
            on conflict do nothing
            """
        new_line =[currency_num, unit, rate, db_date] 
    
        insert(connection, insert_q, new_line)
        
# mode = T/F; T = day, F = month
def parsing_entrypoint(mode: bool, day=None, month=None, year=None):
    connection = open_connection()
    if mode is True:
        if day is None:
            d = date.today()
        else: 
            d = date(year, month,day)

        get_day_data(connection, d)
        

    elif mode is False:
        days_in_month = calendar.monthrange(year, month)[1]
        for day in range(1, days_in_month+1):
            d = date(year, month,day)
            get_day_data(connection, d)
    
    close_connection(connection)
