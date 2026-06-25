import random 
import discord
from dotenv import load_dotenv
import os
import time
from quotesday_list import quote_of_da_day
from quotes_list import quotes
from discord.ext import tasks, commands
from discord import message

load_dotenv()
token = os.getenv('DISCORD_TOKEN')


bot = commands.Bot(command_prefix='!', intents=discord.Intents.all(), help_command=None)

@tasks.loop(hours=24)
async def quoteofday():
    channel = bot.get_channel(1519726365597896818)
    await channel.send(f'*Заряжаем день цитатой . . .*\n{random.choice(quote_of_da_day)}')
    print('Общая цитата дня выведена успешно.')


@bot.event
async def on_ready():
    print(f'Бот {bot.user.name} успешно запущен и готов к работе.')
    quoteofday.start()
    
    
@bot.event
async def get_message(message):
    if message.author.bot:
        return
    await bot.process_commands(message)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        seconds = int(error.retry_after)
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        if hours == 0:
            await ctx.send(f'Ты уже получил свою цитату , возвращайся через {minutes} минут.')
        else:
            await ctx.send(f'Ты уже получил свою цитату , возвращайся через {hours} часов и {minutes} минут.')
            
    
@bot.command()
async def ping(ctx):
    await ctx.send('Понг, бразе.')
    

@commands.cooldown(1, 24*60*60, commands.BucketType.user)
@bot.command()
async def myquote(ctx):
    await ctx.send(f'*Твоя цитата дня ... *\n{random.choice(quotes)}')
    

@bot.command
async def git(ctx):
    await ctx.reply('Ссылка на github проект : \n')


@bot.command()
async def help(ctx):
    await ctx.send(f'{ctx.author.name} , вот список доступных команд : \n !help - справка о всех командах \n !myquote - рандомная цитата для тебя ( раз в 24 часа )\n !git - ссылка на гитхаб проект \n !ping - проверка бота на работоспособность')

bot.run(token)


