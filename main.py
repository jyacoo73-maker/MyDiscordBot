import discord
import os
from keep_alive import keep_alive  # keep_alive.pyから関数をインポート

# Botのクライアントを作成します。インテントの設定を忘れずに。
intents = discord.Intents.default()
intents.message_content = True  # メッセージの内容を読み取るために必要
client = discord.Client(intents=intents)

# Botが起動したときにターミナルにメッセージを表示
@client.event
async def on_ready():
    print(f'Logged in as {client.user}!')

# メッセージを受信したときの処理
@client.event
async def on_message(message):
    # Bot自身のメッセージには反応しないようにする
    if message.author == client.user:
        return

    # 「/hello」と入力されたら「Hello!」と返信
    if message.content.startswith('/hello'):
        await message.channel.send('Hello!')

    # --- ここにあなたのBotの機能を追加していきます ---


# --- ここからが24時間稼働のためのコード ---

# Webサーバーを起動する
keep_alive()

# Botを起動する
# このコードは必ず一番最後に配置してください
try:
    client.run(os.getenv("DISCORD_BOT_TOKEN"))
except discord.errors.LoginFailure as e:
    print("Discordのトークンが不正です。Koyebの環境変数を確認してください。")