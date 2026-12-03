import csv
import random
from pathlib import Path

SPREADS = {"One card": ("Focus",), "Three cards": ("Past", "Present", "Future")}


def load_deck():
    with Path(__file__).with_name("cards.csv").open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def draw_reading(deck, spread, allow_reversed, question):
    positions = SPREADS[spread]
    cards = random.sample(deck, len(positions))
    sections = [question.strip()] if question.strip() else []

    for position, card in zip(positions, cards):
        orientation = random.choice(("upright", "reversed")) if allow_reversed else "upright"
        sections.append(
            f"{position} · {card['name']} ({orientation})\n{card[orientation]}"
        )

    return "\n\n".join(sections)


def main():
    import customtkinter as ctk

    deck = load_deck()
    window = ctk.CTk()
    window.title("Tarot Reader")
    window.geometry("560x550")

    question = ctk.CTkEntry(window, placeholder_text="What is on your mind? (optional)")
    question.pack(fill="x", padx=24, pady=(24, 12))
    spread = ctk.CTkOptionMenu(window, values=list(SPREADS))
    spread.pack(anchor="w", padx=24)
    reversals = ctk.CTkCheckBox(window, text="Include reversed cards")
    reversals.pack(anchor="w", padx=24, pady=12)

    def draw():
        reading = draw_reading(deck, spread.get(), reversals.get(), question.get())
        result.configure(state="normal")
        result.delete("1.0", "end")
        result.insert("1.0", reading)
        result.configure(state="disabled")

    ctk.CTkButton(window, text="Draw cards", command=draw).pack(anchor="w", padx=24)
    result = ctk.CTkTextbox(window, wrap="word", state="disabled")
    result.pack(fill="both", expand=True, padx=24, pady=18)
    window.mainloop()


if __name__ == "__main__":
    main()
