import time, sys, random, getpass

# --- Helpers ---
def glitch_print(text, delay=0.05):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write("\n")
    sys.stdout.flush()

def fake_delete(name):
    files = [
        "Deleting StickmanVersusProject...",
        "Deleting characters.png...",
        "Deleting story_mode.txt...",
        "Deleting save_data...",
        "Deleting universe.codes...",
        "Deleting reality.exe...",
        f"Deleting memories_of_{name}.sav..." if name else "Deleting memories_of_player.sav...",
        "Deleting YOU..."
    ]
    for f in files:
        glitch_print(f, 0.03)
        time.sleep(0.5)
    glitch_print("...DONE", 0.05)
    time.sleep(1)

def creepy_countdown():
    for i in range(10, 0, -1):
        glitch_print(f"System shutdown in {i}...", 0.1)
        time.sleep(0.5)
    glitch_print("0", 0.05)
    time.sleep(1)

# --- Generate random glitchy line ---
def random_glitch_line(length=20):
    chars = "01010101001010▓▒░█▌▐<>[]{}@#$%^&*"
    return ''.join(random.choice(chars) for _ in range(length))

# --- Main cursed game ---
def game_000_full():
    # 1. Warning
    glitch_print("WARNING: You are about to enter a corrupted build.", 0.05)
    glitch_print("Press Enter at your own risk...", 0.05)
    time.sleep(0.5)

    # 2. Ask for name
    name = input("Enter your name: ").strip()
    if not name:
        try:
            name = getpass.getuser()
        except Exception:
            name = "Player"

    # 3. Disturbing / fourth-wall-breaking text
    lines_disturbing = [
        f"Hello, {name}. You were expected.",
        "The code watches your fingers.",
        "Every press you make leaves a mark.",
        "Even this warning is too late.",
        "Do you remember the versions you ignored?",
        "Future updates 1.0, 1.5, 2.0… are waiting for you in 3.0.",
        "The stickmen whisper your name in the spaces you forgot.",
        "They know your curiosity.",
        f"They see you pressing Enter right now, {name}.",
        "Reality bends around corrupted text.",
        "You cannot undo what you have just started.",
        "We hope you enjoy the preview of 0.0.0…",
        "Every line you read becomes a corridor.",
        "And we live in those corridors.",
        "*psssst... you cannot leave now...*",
        "*...the versions ahead are watching...*",
        f"*Your actions are logged, {name}... in the whispers.*"
    ]

    for line in lines_disturbing:
        glitch_print(line, 0.05)
        time.sleep(0.5)

    fake_delete(name)
    time.sleep(1)
    glitch_print("\nSystem integrity: 0%", 0.03)
    glitch_print("Reality collapsing...", 0.03)
    time.sleep(2)
    glitch_print("\nDo you hear them whispering?...", 0.05)
    time.sleep(2)
    glitch_print(f"*psssst... {name}, you should not be here...*", 0.05)
    time.sleep(2)
    glitch_print("*they are watching you...*", 0.05)

    creepy_countdown()
    glitch_print("\nToo late to escape.", 0.05)
    time.sleep(1)
    glitch_print("You are now part of the corrupted build.", 0.05)
    time.sleep(2)

    # 4. Endless red/yellow/magenta/cyan corrupted flood with glitch symbols
    colors = ["\033[91m", "\033[93m", "\033[95m", "\033[96m"]  # red, yellow, magenta, cyan
    while True:
        color1 = random.choice(colors)
        color2 = random.choice(colors)
        line1 = random_glitch_line(random.randint(15, 25))
        line2 = random_glitch_line(random.randint(15, 25))
        sys.stdout.write(f"{color1}CORRUPTED {line1}\033[0m ")
        sys.stdout.write(f"{color2}{line2}\033[0m\n")
        sys.stdout.flush()
        time.sleep(0.005)  # fast for intense flood

# Run the cursed game
game_000_full()