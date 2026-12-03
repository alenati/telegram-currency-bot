from parsing_tool.get_curr_info import get_all_month_data, get_one_day_data
import click 
from datetime import datetime
import pytz


moscow_tz = pytz.timezone('Europe/Moscow')
now = datetime.now(moscow_tz).date()

@click.group()
def parse():
    pass


@parse.command()
@click.option("--period" , default=f"{now.day}-{now.month}-{now.year}", type = click.DateTime(formats={"%d-%m-%Y"}), help = "")
def day(period):
    get_one_day_data(period)

@parse.command()
@click.option("--period" , default=f"{now.month}-{now.year}", type = click.DateTime(formats={"%m-%Y"}), help = "")
def month(period):
    get_all_month_data(period.year, period.month)


if __name__ == '__main__':
    parse()
    
