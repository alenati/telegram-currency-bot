from parsing_tool.get_curr_info import parsing_entrypoint
import click 
from datetime import datetime, date
from zoneinfo import ZoneInfo
from config import Config

try:
    timezone_string = Config.TIMEZONE
    moscow_tz=ZoneInfo(timezone_string)
    now = datetime.now(moscow_tz).date()
except Exception:
    timezone = ZoneInfo("UTC")
    now = datetime.now(timezone).date()

@click.group()
def parse():
    pass


@parse.command()
@click.option("--period" , default=f"{now.day}-{now.month}-{now.year}", type = click.DateTime(formats={"%d-%m-%Y"}), help = "")
def day(period):
    parsing_entrypoint(True, period.day, period.month, period.year)
    #get_one_day_data(period)

@parse.command()
@click.option("--period" , default=f"{now.month}-{now.year}", type = click.DateTime(formats={"%m-%Y"}), help = "")
def month(period):
    parsing_entrypoint(False, period.day, period.month, period.year)
    #get_all_month_data(period.year, period.month)


if __name__ == '__main__':
    parse()
    
