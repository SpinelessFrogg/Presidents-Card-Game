import random

class Card:
    # All options for cards
    SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    RANKS = ['3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A', '2']

    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
    # names each card
    def __repr__(self):
        return f"{self.rank} of {self.suit}"

class Deck:
    # creates the deck
    def __init__(self):
        self.cards = [Card(suit, rank) for suit in Card.SUITS for rank in Card.RANKS]
    # shuffles the deck
    def shuffle(self):
        random.shuffle(self.cards)
    # creates hands for players
    def deal(self, num_players=4):
        self.shuffle()
        hands = [[] for _ in range(num_players)]
        for i, card in enumerate(self.cards):
            hands[i % num_players].append(card)
        return hands

    # start game
    @staticmethod
    def play_turns(hands):
        num_players = len(hands)
        players = list(range(num_players))
        rankings = []
        current_player_idx = 0
        last_play = None
        passes = [False] * num_players

        while len(rankings) < num_players:
            # Remove players who have emptied their hand
            for i in range(len(players) - 1, -1, -1):
                if not hands[players[i]] and players[i] not in rankings:
                    rankings.append(players[i])
                    print(f"Player {players[i] + 1} has finished and is ranked {len(rankings)}!")
                    passes[players[i]] = True  # Mark as passed

            # If only one player left, they are last
            if len(rankings) == num_players - 1:
                for i in players:
                    if i not in rankings:
                        rankings.append(i)
                        print(f"Player {i + 1} is last!")
                break

            # If all active players have passed, start a new round
            active_players = [i for i in players if hands[i] and i not in rankings]
            if all(passes[i] for i in active_players):
                print("\nAll players have passed. Starting a new round.")
                last_play = None
                passes = [False] * num_players

            # Find next player in circulation
            while True:
                current_player = players[current_player_idx % len(players)]
                if not hands[current_player] or passes[current_player]:
                    current_player_idx += 1
                else:
                    break

            hand = hands[current_player]
            print(f"\nPlayer {current_player + 1}'s turn. Hand: {hand}")
            # show previous cards played
            if last_play:
                print(f"Last play: {last_play['cards']} by Player {last_play['player'] + 1}")
            action = input("Type 'play' to play cards or 'pass' to pass: ").strip().lower()

            if action == 'pass':
                passes[current_player] = True
            elif action == 'play':
                play_input = input("Enter card(s) to play (e.g., '3 of Hearts, 3 of Diamonds'): ")
                play_cards = []
                for card_str in play_input.split(','):
                    card_str = card_str.strip()
                    for card in hand:
                        if str(card) == card_str:
                            play_cards.append(card)
                            break
                if not play_cards:
                    print("Invalid cards. Try again.")
                    continue
                ranks = [card.rank for card in play_cards]
                if len(set(ranks)) != 1:
                    print("All cards must have the same rank.")
                    continue
                if last_play and (len(play_cards) != len(last_play['cards']) or
                                  Card.RANKS.index(ranks[0]) <= Card.RANKS.index(last_play['cards'][0].rank)):
                    print("Play must be same number of cards and higher rank than previous.")
                    continue
                for card in play_cards:
                    hand.remove(card)
                last_play = {'cards': play_cards, 'player': current_player}
                passes = [False] * num_players  # Reset passes
                print(f"Player {current_player + 1} played: {play_cards}")
            else:
                print("Invalid action. Try again.")
                continue

            current_player_idx += 1

        # Show rankings
        titles = ["President", "Vice-President", "Vice-Scum", "Scum"]
        print("\nFinal Rankings:")
        for i, player in enumerate(rankings):
            title = titles[i] if i < len(titles) else f"Rank {i+1}"
            print(f"{title}: Player {player + 1}")

# create deck, deal hands, and start game
deck = Deck()
hands = deck.deal()
Deck.play_turns(hands)
