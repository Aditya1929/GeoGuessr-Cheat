
import numpy as np
import pyautogui
from google import genai
from google.genai import types
import keyboard
import time
import os
import tkinter as tk
 

def capture_screen1():
    pyautogui.screenshot("image1.png")

def capture_screen2():
    pyautogui.screenshot("image2.png")

def capture_screen3():
    pyautogui.screenshot("image3.png")


def vision_call():
    client = genai.Client(api_key="AIzaSyBIoHUufx2IXvlaJ35OFqZbI_rSi-YYEKg")
    images = ['image1.png', 'image2.png', 'image3.png']

    contents = [
            "name the country that you think these images are from to the best of your ability. city name along with country if you're confident. those two words only"
        ]
    
    for path in images:
        with open(path, 'rb') as f:
            img_bytes = f.read()
        contents.append(
            types.Part.from_bytes(
                data=img_bytes,
                mime_type="image/png"
            )
        )


    # Create the prompt with text and multiple images
    response = client.models.generate_content(

        model="gemini-3-flash-preview",
        contents=contents
    )

    root = tk.Tk()
    root.attributes("-topmost", True)
    root.geometry('150x150')
    label = tk.Label(root, text=response.text, font=("Arial", 10))
    label.pack()
    root.after(3000, root.destroy)
    root.mainloop()

    for path in images:
        if os.path.exists(path):
            os.remove(path)

keyboard.add_hotkey('a', capture_screen1)
keyboard.add_hotkey('b', capture_screen2)
keyboard.add_hotkey('c', capture_screen3)
keyboard.add_hotkey('g', vision_call)
keyboard.wait('esc')

