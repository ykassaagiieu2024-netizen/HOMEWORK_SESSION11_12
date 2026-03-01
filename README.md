# Sessions 11–12 Homework — Unique Words

This script downloads **2 Project Gutenberg books** from **2 different authors** and checks **who used more unique words**.

**Books:**
- Franz Kafka — *The Metamorphosis* (`pg5200.txt`)
- Charlotte Perkins Gilman — *The Yellow Wallpaper* (`pg1952.txt`)

**How it works:**
- download with `requests.get()`
- save to `.txt`
- clean punctuation + lowercase
- count words in a dictionary
- compare `len(dict)` for each book

Run: `Homework.py`
