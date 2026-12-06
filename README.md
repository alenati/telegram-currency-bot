# Telegram Currency Bot 

# Data Sources 
## Currencies Values 
## News 

# Prerequirements
```sh
git clone 
```

```sh
cp .env.example .env
```

# User Guide 

## Entry Point 

# Architecture 
## Python Side
### Node 1
Checking for correct .env configuration.
Testing of PostgreSQL conncetion, Telegram Bot correct API, News correct API and Mongo connection
### Node 2 
Bot Loop 
## Database Side

## Parsing via API & Loading data into the PostgreSQL Table 
All the code related to the parsing is in /parsing_tool directory. 
### Manual Parsing
To run parsing manually (from project root):
``` sh
python3 -m parsing_tool.manual [MONTH/DAY] --period [PERIOD]   
```
You have two options of parsing:
1. To parse all month
2. To parse one exact day only 
3. TBD: All year or ranged period 

By default the script will parse current month/day. 

Examples of running:
``` sh
python3 -m parsing_tool.manual month --period 03-2020   #parse all in March 2020
python3 -m parsing_tool.manual day --period 03-03-2020  # parse 03.03.2020
python3 -m parsing_tool.manual month    # parse current month
python3 -m parsing_tool.manual day  # parse current day
```

### cron job 

# Naming Convention 


# Run Pytest for smoke test
``` sh
python -m pytest
```

# TODO: README upd after every change 
- [x] parsing_tool/manual_parsing.py (high)
- [x] config for timezone (mid) + pytz deprecated, ZoneInfo added
- [x] parsing_tool/get_curr_info inserting in separate block (high)
- [x] logs in parsing tool (high)
- [ ] cron job (low)
- [x] parsing tests (high)
- [ ] more options of parsing, e.g. range, year etc. (mid)
- [ ] news correct
- [ ] list of currencies codes
- [ ] starting config for every user, e.g. language, notifications
