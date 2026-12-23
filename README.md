# Royal-Casino-Game

My first standalone Python game built from scratch — a text-based 3-card casino betting game with a buy-in, multi-round wagering, and a computer opponent.

## How to Play
1. Each player gets three random cards from `1` to `13`.
2. Enter your starting funds to cover the `$1000` buy-in.
3. Place bets across up to 4 rounds (or call off / stop early).
4. At showdown, whoever has the highest card sum wins the cashpool.

## How to Run
```bash
python royal_casino.py
```

## Notes & v2 Ideas
- Built in a single sitting (v1) using `random`, lists, conditionals, and loops.
- Planned upgrades: track `wallet` after each bet, handle ties (`sum_1 == sum_2`), and include the buy-in in the pot.
