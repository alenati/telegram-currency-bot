from aiogram import Router
from aiogram.filters import Command
from aiogram import types
from aiogram.fsm.context import FSMContext
import functions 
import states
from aiogram.types import ReplyKeyboardMarkup
import buttonlist
from datetime import datetime
from translator import Translate
from zoneinfo import ZoneInfo
from config import Config




router_commands = Router()
translator = Translate()

@router_commands.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    await state.set_state(states.CurrState.start)
    answer = translator.get("greetings")
    lang_keyboard = await functions.get_lang_keyboard()
    await message.answer(answer, reply_markup=lang_keyboard)
    

@router_commands.message(Command("help"))
async def help(message:types.Message):
    answer = translator.get("help")
    await message.answer(answer)

@router_commands.message(Command("subscribe"))
async def subscribe(message:types.Message, state: FSMContext):
    new_keyboard = await functions.get_custom_keyboard(message.from_user.id, "unsub")
    await message.answer("Выбери валюту из списка или напиши её код (в формате XXX или /XXX) для подписки:", reply_markup=new_keyboard)
    await state.set_state(states.CurrState.subs)

@router_commands.message(Command("unsubscribe"))
async def unsubscribe(message:types.Message, state: FSMContext):
    new_keyboard = await functions.get_custom_keyboard(message.from_user.id, "sub")
    await message.answer("Выбери валюту из списка или напиши её код (в формате XXX или /XXX) для отписки:", reply_markup=new_keyboard)
    await state.set_state(states.CurrState.unsubs)


@router_commands.message(Command("currency"))
async def subscribe(message: types.Message, state: FSMContext):
    await state.set_state(states.CurrState.view)
    currencies = buttonlist.get_currencies()
    keyboard = buttonlist.create_currency_keyboard(currencies)
    await message.answer("Выбери валюту из списка или напиши её код (в формате XXX или /XXX) для просмотра подробной информации по валюте:", reply_markup=keyboard)

@router_commands.message(Command("graph"))
async def generate_graph(message: types.Message, state: FSMContext):
    await state.set_state(states.CurrState.graph)
    keyboard = ReplyKeyboardMarkup(
        keyboard = buttonlist.buttons,
        resize_keyboard = True,
        one_time_keyboard = True
    )
    await message.answer("Выбери валюту из списка для генерации графика:", reply_markup=keyboard)

@router_commands.message(Command("today"))
async def today (message: types.Message):

    moscow_tz=ZoneInfo(Config.TIMEZONE)
    moscow_time = datetime.now(moscow_tz)


    last_dates = await functions.get_last_date()
    last_date_li = last_dates[0]
    date_obj = last_date_li['date']
    last_date_str =date_obj.strftime("%Y-%m-%d")
    last_date = datetime.strptime(last_date_str, "%Y-%m-%d").date()
    print(last_date)
    records = await functions.get_last_updates(last_date)
    format_last_date = last_date.strftime("%d.%m.%Y")
    answer = ""
    answer += (f"На сегодня, {moscow_time.day}.{moscow_time.month}.{moscow_time.year} {moscow_time.hour}:{moscow_time.minute} по МСК, действует курс валют, "
                f"обновленный {format_last_date} в 12:00 по МСК.\n\n")
    for record in records:
        answer += f"{record['currency_name']} ({record['currency_code']}):\n{record['unit']} за {record['rate']} Российских рублей (RUR)\n\n"

    await message.answer(answer)



@router_commands.message(Command("clist"))
async def clist(message: types.Message):
    rows = await functions.get_subscription_list(message.from_user.id)
    ans = f"Ваши подписки:\n\n"
    for row in rows:
        ans += f"{row['currency_name']}: {row['unit']} {row['currency_code']} за {row['rate']} RUR\n\n"
    await message.answer(f"{ans}")


        
