# Magic 8-Ball

This is a small Python program that gives a random answer to a question, like a real Magic 8-Ball.

## What it does

- Takes a question from the user.
- Picks one random response.
- Keeps running until the user types `quit` (capital letters also work).
- Does not accept an empty question.
- Has three answer categories: normal, funny and motivational.

## How to run

You need Python 3 installed.

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python magic_8_ball.py
```

On some systems, use `python3` instead of `python`.

## Sample output

```text
Magic 8-Ball
Available categories: normal, funny, motivational
Type 'quit' whenever you want to stop.

Ask a question: Will I finish my assignment?
Choose a category (press Enter for normal): 
Magic 8-Ball: Ask again later

Ask a question: Will I get better at Python?
Choose a category (press Enter for normal): motivational
Magic 8-Ball: Keep working. You're getting closer.

Ask a question:
Please enter a question.

Ask a question: QUIT
Thanks for playing!
```

## Files

- `magic_8_ball.py` - the main program.

## Note

The answers are random, so the same question can get a different answer next time.
