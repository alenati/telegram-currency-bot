from parsing_tool.get_curr_info import parsing_entrypoint
import click 
from datetime import datetime, date
from zoneinfo import ZoneInfo
from config import Config
from logging_config import setup_logger
import logging 


setup_logger()

try:
    timezone_string = Config.TIMEZONE
    tz=ZoneInfo(timezone_string)
    now = datetime.now(tz).date()

    logging.info(f"[TIMEZONE] {timezone_string}")
except Exception:
    timezone = ZoneInfo("UTC")
    now = datetime.now(timezone).date()

    logging.info(f"[TIMEZONE] default: UTC")

@click.group()
def parse():
    pass


@parse.command()
@click.option("--period" , default=f"{now.day}-{now.month}-{now.year}", type = click.DateTime(formats={"%d-%m-%Y"}), help = "")
def day(period):
    logging.info(f"[PARSING] Day {now.day}.{now.month}.{now.year} (DD.MM.YYYY)")
    parsing_entrypoint(True, period.day, period.month, period.year)
    #get_one_day_data(period)

@parse.command()
@click.option("--period" , default=f"{now.month}-{now.year}", type = click.DateTime(formats={"%m-%Y"}), help = "")
def month(period):
    logging.info(f"[PARSING] Month {now.month} (MM) in {now.year} (YYYY)")
    parsing_entrypoint(False, period.day, period.month, period.year)
    #get_all_month_data(period.year, period.month)


if __name__ == '__main__':
    parse()
    
