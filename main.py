import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import pygame

def play_music(folder, music_file):

    file_path = os.path.join(folder, music_file)

    if not os.path.exists(file_path):
        print("File not found")
        return

    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()

    print(f"\n Playing {music_file}")
    print("Commands: [P]ause, [S]top, [R]esume")

    while True:

        command = input("> ").upper()

        if command == "P":
            pygame.mixer.music.pause()
            print("\n Paused")
        elif command == "R":
            pygame.mixer.music.unpause()
        elif command == "S":
            pygame.mixer.music.stop()
            print("\n Stopped")
            return
        else:
            print("Invalid command")

def main():

    try:
        pygame.mixer.init()
    except pygame.error as error:
        print("Fail on initializing audio ", error)
        return

    folder = "music"

    if not os.path.isdir(folder):
        print(f"Folder '{folder}' not found ")
        return


    music_files = [file for file in os.listdir(folder) if file.endswith(".mpeg")]

    if not music_files:
        print(f"No music files found in folder '{folder}'")
        return

    while True:
        print("Spotifake")
        print("avaible songs: ")

        for index, song in enumerate(music_files, start=1):
            print(f"{index}. {song}")

        choice_input = input("\nEnter  the songs index number: (or q to quit)")

        if choice_input == "q":
            print("Quitting")
            break

        if not choice_input.isdigit():
            print("Invalid input, enter a number")
            continue

        choice = int(choice_input) - 1

        if 0 <= choice < len(music_files):
            play_music(folder, music_files[choice])
        else:
            print("Invalid input, enter a number")

if __name__ == '__main__':
    main()
