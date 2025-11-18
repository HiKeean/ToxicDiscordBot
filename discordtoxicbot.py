import discord
import joblib
import numpy as np
import tensorflow as tf
from discord.ext import commands


# TOKENS = "ENTER_YOUR_TOKEN_HERE"

tokenizer = joblib.load("tokenizer.pkl", 'rb')
print("Tokenizer Loaded")

model = tf.keras.models.load_model("lstmcnnmodel")
print("Model Loaded")
response = ["Did you kiss your mother with that mouth ?", "Watch are what you saying !", "Toxic behaviour is not tolerated in this channel !", "Please speak politely"]

intents = discord.Intents.default()
intents.message_content = True


client = discord.Client(intents=intents)
bot = commands.Bot(intents=intents, command_prefix="!")


@client.event
async def on_ready():
    print(f'Logged on as {client.user}!')

@client.event
async def on_message(message):


    if message.author == client.user:
        return
    
    max_comment_length = 600   
    input = [message.content]
    transformed_text = tokenizer.texts_to_sequences(input)
    transformed_text = tf.keras.utils.pad_sequences(transformed_text, maxlen=max_comment_length)
    prediction = model.predict(transformed_text)

    if(np.round(prediction) == 1):
        await(message.delete())
        await message.channel.send(np.random.choice(response))

@bot.command(pass_context = True)
async def clear(ctx, number):
    mgs = [] 
    number = int(number) 
    async for x in bot.logs_from(ctx.message.channel, limit = number):
        mgs.append(x)
    print("test satu dua")
    await bot.delete_messages(mgs)

client.run(TOKENS)