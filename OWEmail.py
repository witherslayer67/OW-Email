import random
import pyperclip as pyperclip

print("This program will close after inputting all your information and your signiture will be copied to your clipboard.")

user = input("What is your name? ")
email = input("What is your email? ")
role = input("What is your role? ")

voiceLinePool = [
    # Sigma
    'Why seek answers when we do not know the question?',
    'Ah, so like a spherical cow!',
    'Are fingers merely hand-toes? Or are toes feet fingers?',
    'Science rarely rewards overconfidence.',
    'Haha! A breakthrough is near! Just keep it together. Keep it together... keep it together... keep it together... ',
    "I don't think you understand the gravity of this situation.",
    "Many find the universe confusing. That's the beauty of it.",
    "Don't just sit there with your mouth full of teeth.",
    "People often ask me to explain escape velocity at parties... I don't go to many parties.",
    "Extraordinary claims require extraordinary evidence.",
    "The calculations should have been correct!",
    "Reduce your expectations to zero.",
    "The man who enters Hell is not the man who leaves.",
    "What has risen may sink, and what has sunk may rise.",
    "Kneel.",
    'She claimed I am a "threat to myself and others"... though I cannot recall why.',
    "We never plan for our creations to escape our control.",
    "An ant on the ceiling! Where are you going, little friend?",
    "Bow before the grace of the Infinite.",
    "The Nebula is mine!",
    "Most go through life unchallenged, except at the final moment.",
    "Succumb to my infinite might!",
    "The stars themselves shall obey my will.",
    "You serve your Emperor well.",
]

random_Index = random.randint(0, len(voiceLinePool)-1)

emailSignature = (
        voiceLinePool[random_Index] + "," + "\n" +
        user + "\n" +
        email + "\n" +
        role)

print(emailSignature)

pyperclip.copy(emailSignature)
