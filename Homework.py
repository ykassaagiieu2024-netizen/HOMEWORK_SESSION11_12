# Choose 2 books written by 2 different authors.
# Determine which author used more unique words in his/her book.

#The 2 books I chose are from Franz Kafka (The Metamorphosis) and Charlotte Perkins Gilman (The Yellow Wallpaper)

import requests

def download_book(url, filename):
    """
    download a book given a url
    :param url: the url containing the book
    :param filename: where to save it
    :return: None
    """
    response = requests.get(url)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(response.text)

def word_frequency(book_filename):
    """
    Count word frequencies in a book file.
    :param book_filename: filename of the book file
    :return: dict word -> frequency
    """
    word_dict = {}
    special_char = ",?.!;”’:\"()\n\r\t"

    with open(book_filename, encoding="utf-8") as f:
        for line in f:
            for c in special_char:
                line = line.replace(c, "")
            line = line.lower()
            words = line.split()

            for word in words:
                if word not in word_dict:
                    word_dict[word] = 1
                else:
                    word_dict[word] += 1

    return word_dict


kafka_url = "https://www.gutenberg.org/cache/epub/5200/pg5200.txt"
gilman_url = "https://www.gutenberg.org/cache/epub/1952/pg1952.txt"

kafka_file = "kafka.txt"
gilman_file = "gilman.txt"

download_book(kafka_url, kafka_file)
download_book(gilman_url, gilman_file)

kafka_dict = word_frequency(kafka_file)
gilman_dict = word_frequency(gilman_file)

kafka_unique = len(kafka_dict)
gilman_unique = len(gilman_dict)

print("Kafka unique words:", kafka_unique)
print("Gilman unique words:", gilman_unique)

if kafka_unique > gilman_unique:
    print("Kafka used more unique words.")
elif gilman_unique > kafka_unique:
    print("Gilman used more unique words.")
else:
    print("They used the same number of unique words.")

#This is the output:
# Kafka unique words: 3210
# Gilman unique words: 1840
# Kafka used more unique words.