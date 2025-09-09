import tkinter as tk
from PIL import ImageTk, Image
import pathlib
import requests

TITLE = "Kayne Quote"
BACK_GROUND_PATH = pathlib.Path("images/background.png")
KAYNE_PATH = pathlib.Path("images/kanye.png")
ICO_PATH = pathlib.Path("images/kanye.ico")
FONT = "Comic Sans MS", 16, "bold"
FONT_COLOR = "white"

URL = "https://api.kanye.rest/"
PADDING = {"x": 50, "y": 15}


def get_quote():
    try:
        response = requests.get(URL)
        response.raise_for_status()
        data = response.json()
        quote_canvas.itemconfig(quote_canvas_txt, text=data["quote"])
    except requests.exceptions.RequestException as error:
        print(f"error fetching kayne api: {error}")


root = tk.Tk()
root.title(TITLE)

background_img = Image.open(BACK_GROUND_PATH)
background_width, background_height = background_img.size

background_img = ImageTk.PhotoImage(background_img)

kayne_img = Image.open(KAYNE_PATH)
kayne_img.save(ICO_PATH)
kayne_img = ImageTk.PhotoImage(kayne_img)

root.iconbitmap(ICO_PATH)
root.config(padx=PADDING["x"])

quote_canvas = tk.Canvas(root)
quote_canvas.config(width=background_width, height=background_height)
quote_canvas.create_image(
    background_width / 2, background_height / 2, image=background_img
)
quote_canvas_txt = quote_canvas.create_text(
    background_width / 2,
    background_height / 2,
    text="",
    fill=FONT_COLOR,
    font=FONT,
    width=0.9 * background_width,
)
quote_canvas.pack(pady=PADDING["y"])

kayne_btn = tk.Button(root)
kayne_btn.config(
    image=kayne_img, highlightthickness=0, borderwidth=0, command=get_quote
)
kayne_btn.pack(pady=PADDING["y"])
get_quote()

root.mainloop()
