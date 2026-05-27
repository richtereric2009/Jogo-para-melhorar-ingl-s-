import random
import time
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator

# 🎮 SPEAK ENGLISH GAME

duration = 4
sample_rate = 44100
recognizer = sr.Recognizer()

# 📚 PALAVRAS POR NÍVEL

words_by_level = {

    "fácil": [
        "gato",
        "cachorro",
        "maçã",
        "leite",
        "sol",
        "mesa",
        "carro",
        "banana",
        "água",
        "porta",
        "janela",
        "flor"
    ],

    "médio": [
        "casa",
        "escola",
        "amigo",
        "janela",
        "amarelo",
        "cidade",
        "computador",
        "cadeira",
        "telefone",
        "mercado",
        "família",
        "dinheiro"
    ],

    "difícil": [
        "tecnologia",
        "universidade",
        "informação",
        "pronúncia",
        "imaginação",
        "desenvolvimento",
        "responsabilidade",
        "conhecimento",
        "extraordinário",
        "internacional",
        "comunicação",
        "possibilidade"
    ]
}

# 🏆 VARIÁVEIS DO JOGO

score = 0
combo = 0
max_rounds = 5
errors = 0
max_errors = 3

# 🎯 ESCOLHER DIFICULDADE

def choose_difficulty():

    print("\n🎯 ESCOLHA A DIFICULDADE")
    print("1 - Fácil 😄")
    print("2 - Médio 😎")
    print("3 - Difícil 🔥")

    while True:

        option = input("\nDigite 1, 2 ou 3: ")

        if option == "1":
            return words_by_level["fácil"]

        elif option == "2":
            return words_by_level["médio"]

        elif option == "3":
            return words_by_level["difícil"]

        else:
            print("❌ Opção inválida!")

# 🎤 GRAVAR ÁUDIO

def record_audio():

    print("\n🎤 Fale agora!")

    audio = sd.rec(
        int(sample_rate * duration),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    wav.write("Output.wav", sample_rate, audio)

    print("⏳ Processando áudio...")

# 🗣️ RECONHECER FALA

def recognize_speech():

    with sr.AudioFile("Output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(
            audio,
            language="en-US"
        )

        return text.lower()

    except sr.UnknownValueError:
        return None

    except sr.RequestError as e:
        print(f"❌ Erro no serviço: {e}")
        return None

# 🎮 RODADA

def play_round(word):

    global score
    global combo
    global errors
    global max_errors

    translated = GoogleTranslator(
        source='pt',
        target='en'
    ).translate(word)

    print("\n=================================")
    print(f"📖 Palavra: {word}")
    print("🗣️ Pronuncie em inglês!")
    print("=================================")

    time.sleep(1)

    record_audio()

    spoken = recognize_speech()

    if spoken is None:

        print("❌ Não foi possível reconhecer sua voz.")

        combo = 0
        errors += 1

        print(f"💀 Erros: {errors}/{max_errors}")

        return

    print(f"\n🎧 Você disse: {spoken}")
    print(f"✅ Resposta correta: {translated.lower()}")

    # VERIFICA ACERTO

    if translated.lower() in spoken:

        combo += 1

        # Pontuação base
        gained_points = 10

        # Bônus de combo
        if combo >= 2:
            bonus = combo * 2
            gained_points += bonus

            print(f"🔥 COMBO x{combo}!")
            print(f"⚡ Bônus de combo: +{bonus} pontos!")

        score += gained_points

        print("🎉 CORRETO!")
        print(f"➕ Você ganhou {gained_points} pontos!")

    else:

        print("❌ ERRADO!")

        combo = 0
        errors += 1
        print(f"💀 Erros: {errors}/{max_errors}")

# 🚀 INÍCIO DO JOGO

print("""
=================================================
🎮 WELCOME TO SPEAK ENGLISH GAME 🎮
=================================================

📚 Leia a palavra em português
🎤 Pronuncie em inglês
🏆 Ganhe pontos acertando!

⭐ Cada acerto vale 10 pontos
🔥 Combos dão pontos extras
🎯 Você terá 5 rodadas

Boa sorte! 🍀
=================================================
""")

words = choose_difficulty()
random.shuffle(words)
selected_words = random.sample(
    words,
    min(max_rounds, len(words))
)

# 🔄 LOOP PRINCIPAL

for current_round, word in enumerate(selected_words, start=1):

    print(f"\n🔵 RODADA {current_round}/{max_rounds}")

    play_round(word)
    if errors >= max_errors:

        print("\n☠️ GAME OVER!")
        print("Você excedeu o número máximo de erros!")

        break

    print("\n---------------------------------")
    print(f"🏆 Pontuação atual: {score}")
    print(f"🔥 Combo atual: {combo}")
    print("---------------------------------")

# 🏁 FIM DE JOGO

print("\n=================================================")
print("🏁 FIM DE JOGO!")
print("=================================================")

print(f"\n🏆 Pontuação final: {score}")

# 🥇 RANKING FINAL

if score >= 70:
    print("👑 LENDÁRIO!")
    print("Você domina o inglês!")

elif score >= 50:
    print("😎 INCRÍVEL!")
    print("Ótima pronúncia!")

elif score >= 30:
    print("🙂 MUITO BOM!")
    print("Continue treinando!")

else:
    print("😅 INICIANTE!")
    print("Mais prática e você melhora!")

print("\n🎮 Obrigado por jogar!")
print("🚀 Continue praticando inglês!")
