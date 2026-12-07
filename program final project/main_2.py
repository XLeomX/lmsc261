import csv
import random
from pathlib import Path

import customtkinter as ctk

# dictionary
SPREADS = {"One card": ("Focus",), "Three cards": ("Past", "Present", "Future")}
deck_path = Path(__file__).with_name("cards.csv")

with deck_path.open(encoding="utf-8-sig", newline="") as file:
    deck = list(csv.DictReader(file))

print(f"Loaded {len(deck)} cards from {deck_path}")

#  deck = load_deck()
root = ctk.CTk()
root.title("Tarot Reader")
root.geometry("560x550")

# create question entry box
question_entry = ctk.CTkEntry(root, placeholder_text="What is on your mind? (optional)")
question_entry.pack(fill="x", padx=24, pady=(24, 12))

# create menue botton
spread_menu = ctk.CTkOptionMenu(root, values=list(SPREADS))
spread_menu.pack(anchor="w", padx=24)

# create check box
reversals_checkbox = ctk.CTkCheckBox(root, text="Include reversed cards")
reversals_checkbox.pack(anchor="w", padx=24, pady=12)

# create button
submit_button = ctk.CTkButton(root, text="Draw cards")
submit_button.pack(anchor="w", padx=24, pady=12)

# create result box
result_text = ctk.CTkTextbox(root, wrap="word", state="disabled")
result_text.pack(fill="both", expand=True, padx=24, pady=18)


def display_text(reading):
    result_text.configure(state="normal")
    result_text.delete("1.0", "end")
    result_text.insert("1.0", reading)
    result_text.configure(state="disabled")


def submit_button_pressed():
    positions = SPREADS[spread_menu.get()]
    if len(deck) < len(positions):
        display_text(f"This spread needs {len(positions)} cards.")
        return

    cards_random = random.sample(deck, len(positions))
    question = question_entry.get().strip()
    sections = []

    if question:
        sections.append(question)

    for position, card in zip(positions, cards_random):
        orientation = "upright"
        if reversals_checkbox.get():
            orientation = random.choice(["upright", "reversed"])

        heading = f"{position}: {card['name']} ({orientation})"
        if position == "Focus":
            meaning = card[orientation]
        else:
            meaning = card[f"{position.lower()}_{orientation}"]

        sections.append(f"{heading}\n{meaning}")

    display_text("\n\n".join(sections))


submit_button.configure(command=submit_button_pressed)
root.mainloop()