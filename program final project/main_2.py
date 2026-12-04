import csv
import random
from pathlib import Path
# dictionary
SPREADS = {"One card": ("Focus",), "Three cards": ("Past", "Present", "Future")}
       
    def main():
    import customtkinter as ctk

    deck = load_deck()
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

    root.mainloop()

    # program for drawing the cards
    def draw():
        # reading dictionary and card position and user question
        # drawing result saving it to reading
        reading = draw_reading(deck, spread.get(), reversals.get(), question.get())
        result_text.configure(state="normal")
        # delete the result once click again
        result_text.delete("1.0", "end")
        # giving result from the top
        result_text.insert("1.0", reading)
        # make sure the result doesn't change
        result_text.configure(state="disabled")
    # create button
    ctk.CTkButton(window, text="Draw cards", command=draw).pack(anchor="w", padx=24)
    # create result box
    result_text = ctk.CTkTextbox(window, wrap="word", state="disabled")
    result_text.pack(fill="both", expand=True, padx=24, pady=18)
    # Wait for user input and respond to events such as button clicks.
    window.mainloop()

# Start the app when this file is run directly.
if __name__ == "__main__":
    main()


def load_deck():
    # open cards.csv file
    with Path(__file__).with_name("cards.csv").open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def draw_reading(deck, spread, allow_reversed, question):

    positions = SPREADS[spread]
    # make sure not getting the same card for twice
    cards_random = random.sample(deck, len(positions))
    # putting user question in the top
    sections = [question.strip()] if question.strip() else []
    # make sure the order is correct
    for position, card in zip(positions, cards):
        # make sure every card can have different position randomly
        orientation_random = random.choice(("upright", "reversed")) if allow_reversed else "upright"
        sections.append(
            f"{position} · {card['name']} ({orientation_random})\n{card[orientation_random]}"
        )
    # leaving space for the text (easy to read)
    return "\n\n".join(sections)