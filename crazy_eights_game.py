#!/usr/bin/env python3
"""Crazy Eights — a classic card game against the computer.

Rules: match the top discard by rank or suit. An 8 is wild and lets
you choose a new suit. First player to empty their hand wins.
"""
import random

SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
SUIT_SYMBOL = {"Hearts": "♥", "Diamonds": "♦", "Clubs": "♣", "Spades": "♠"}


def build_deck():
    deck = [(rank, suit) for suit in SUITS for rank in RANKS]
    random.shuffle(deck)
    return deck


def show(card):
    return f"{card[0]}{SUIT_SYMBOL[card[1]]} ({card[1]})"


def playable(card, top, current_suit):
    return card[0] == "8" or card[0] == top[0] or card[1] == current_suit


def choose_suit(hand):
    counts = {s: sum(1 for _, s2 in hand if s2 == s) for s in SUITS}
    return max(counts, key=counts.get)


def main():
    print("=== Crazy Eights ===")
    print("Match rank or suit. 8s are wild. First to empty their hand wins.")
    print("Enter a card number to play it, 'd' to draw, 'q' to quit.\n")
    deck = build_deck()
    player = [deck.pop() for _ in range(7)]
    computer = [deck.pop() for _ in range(7)]
    top = deck.pop()
    while top[0] == "8":
        deck.append(top)
        random.shuffle(deck)
        top = deck.pop()
    current_suit = top[1]
    turn = "player"
    while True:
        print(f"\nTop card: {show(top)}  |  Current suit: {current_suit}")
        print(f"Your hand ({len(player)}): " +
              ", ".join(f"{i+1}:{show(c)}" for i, c in enumerate(player)))
        print(f"Computer has {len(computer)} cards. Deck: {len(deck)}")
        if not player:
            print("You played your last card — YOU WIN! 🎉")
            break
        if not computer:
            print("The computer emptied its hand — computer wins.")
            break
        if turn == "player":
            try:
                choice = input("Your move (number / d / q): ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print("\nThanks for playing!")
                break
            if choice == "q":
                print("Thanks for playing!")
                break
            if choice == "d":
                if deck:
                    player.append(deck.pop())
                    print(f"You drew {show(player[-1])}")
                else:
                    print("Deck is empty — turn passes.")
                turn = "computer"
                continue
            if not choice.isdigit() or not 1 <= int(choice) <= len(player):
                print("Enter a valid card number, 'd' or 'q'.")
                continue
            card = player[int(choice) - 1]
            if not playable(card, top, current_suit):
                print(f"{show(card)} does not match {show(top)} / {current_suit}.")
                continue
            player.remove(card)
            top = card
            if card[0] == "8":
                try:
                    suit = input("Wild 8! Choose a suit (Hearts/Diamonds/Clubs/Spades): ").strip().title()
                except (EOFError, KeyboardInterrupt):
                    suit = choose_suit(player)
                if suit not in SUITS:
                    suit = choose_suit(player)
                    print(f"Invalid suit — chose {suit}.")
                current_suit = suit
                print(f"Suit changed to {current_suit}.")
            else:
                current_suit = card[1]
            print(f"You played {show(card)}")
            turn = "computer"
        else:
            played = None
            for card in computer:
                if playable(card, top, current_suit):
                    played = card
                    break
            if played:
                computer.remove(played)
                top = played
                if played[0] == "8":
                    current_suit = choose_suit(computer)
                    print(f"Computer played {show(played)} and chose {current_suit}.")
                else:
                    current_suit = played[1]
                    print(f"Computer played {show(played)}")
            elif deck:
                computer.append(deck.pop())
                print("Computer drew a card.")
            else:
                print("Computer passes (deck empty).")
            turn = "player"
        if not deck and not any(playable(c, top, current_suit) for c in player + computer):
            print("No one can play and the deck is empty — fewest cards wins!")
            print(f"You: {len(player)} cards, Computer: {len(computer)} cards")
            print("You win!" if len(player) < len(computer) else "Computer wins!" if len(computer) < len(player) else "It's a tie!")
            break


if __name__ == "__main__":
    main()
