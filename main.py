import discord

# Initialize the counter outside of the class
counter = 0

class Client(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):

        global counter
        # Ignore messages sent by the bot itself
        if message.author == self.user:
            return
        
        # Respond to sneezing
        if message.content.startswith(('sneezed', 'Sneezed')):
            await message.channel.send(f'Bless you, {message.author}!')
        
        # Send friendly messages based on keywords
        if message.content.startswith(('gnome', 'jester', 'wizard', 'Wizard', 'Jester', 'Gnome')):
            await message.channel.send(f'Hello {message.author}, hope you have a magical day! ✨')
            await message.channel.send(f'https://greatergood.berkeley.edu/article/item/how_to_be_kind_to_others')

        # Send motivational messages based on 'Tina' keywords
        if 'Tina' in message.content or 'tina' in message.content:
            await message.channel.send(
                "Remember to take care of yourself and let go of things that hold you back. "
                "Stay positive and keep moving forward!"
            )
        if 'loathe' in message.content or 'Loathe' in message.content:
            await message.channel.send(f'Keep pushing forward and find something that makes you happy! 😊')

        if 'Im so casual and laid back' in message.content or 'im so casual and laid back' in message.content:
            await message.channel.send(f'Nice! Relax and enjoy your day! 😎')

        # Increment counter when certain keywords are used
        if message.content.startswith(('bro', 'Bro', 'dud', 'Dude', 'dude')):
            counter += 1  # Increment counter by 1
        
        # Send link when counter reaches 25
        if counter == 25:
            await message.channel.send('https://www.merriam-webster.com/')
            counter = 0  # Reset counter after reaching 25

        # Respond to 'ptv' keyword
        if 'ptv' in message.content:
            await message.channel.send('Keep calm and carry on! 🌟')

        # Respond to 'somali' keyword
        if 'somali' in message.content:
            await message.channel.send('It’s wonderful to celebrate your culture! ❤️')

        if 'remind me' in message.content:
            await message.channel.send('I’ll help you remember as best I can!')

# Set up intents to receive message content
intents = discord.Intents.default()
intents.message_content = True

# Run the bot
client = Client(intents=intents)
client.run('this is the token i removed it here for safety!!!!')
