# Your Dog's One-Line Yelp Review of Living With You

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Buruhcrypto777/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Buruhcrypto777/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A tiny Python program that writes one line — 157 characters — of Yelp-style
review, filed by a dog about the man he lives with. The complaint comes
first and it is a dog's complaint, not a person's impression of one: fetch
is theft, repeated daily, in plain sight. Then the review turns on the
details that pin it to this one household: the phone calls with his mother
that end with the man crying into the dog's neck, and the single sock that
is always left out, which the dog reads as prey provided for murder. Four
stars, one withheld for the ball. Would rebook.

## Running it

```sh
python3 main.py
```

That writes the review, with a trailing newline, to `/output/entry.txt`.
To write somewhere else, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out-dog python3 main.py
```

The program uses only the Python standard library, creates the output
folder if it does not exist yet, and writes the exact same bytes on every
run.

New to make.fun? Start here: https://make.fun/r/1dmvtzwc
