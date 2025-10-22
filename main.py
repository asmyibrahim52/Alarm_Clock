import time
import datetime
import pygame

#pygame is for sound effects. if you don't have it, go to the bottom left corner and click terminal
# then type in 'pip install pygame'

def set_alarm (alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file="MoneybyCardi.mp3"
    is_running = True

    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        (current_time)


        if current_time == alarm_time:
            print("WAKE UP!!!")

            #to play the music, you have to initialize it first then call the music file
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                time.sleep(1)

            is_running= False

        time.sleep(1)


if __name__ == "__main__":
    alarm_time = input("Enter alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)

