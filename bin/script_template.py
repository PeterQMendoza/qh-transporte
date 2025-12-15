"""
Cuenta la ocurrencia de todas las palabras en un texto
y obtiene la salida en formato csv
"""

import sys
import argparse
import string
import csv
from collections import Counter


def collection_to_csv(collection, num=None):
    """
    Escribe coleccion de items y cuenta en formato csv
    """
    collection = collection.most_common()
    if num is None:
        num = len(collection)
    writer = csv.writer(sys.stdout)
    writer.writerows(collection[0:num])

def update_counts(reader, word_counts):
    """
    Actualiza conteo de palabras con dato de otro
    lector/archivo.
    """
    for word, count in csv.reader(reader):
        word_counts[word] += int(count)

#def count_words(reader):
#    """
#    Cuenta la ocurrencia de cada palabra en el string
#    """
#    text = reader.read()
#    chunks = text.split()
#    npunc = [word.strip(string.punctuation) for word in chunks]
#    word_list = [word.lower() for word in npunc if word]
#    word_counts = Counter(word_list)
#    return word_counts

def main(args):
    """ Corre la linea del programa """
    word_counts = Counter()
    for fname in args.infiles:
        with open(fname, 'r') as reader:
            update_counts(reader, word_counts)
    collection_to_csv(word_counts, num=args.num)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        'infiles',
        type=str,
        nargs='*',
        help='Input file names'
    )
    parser.add_argument(
        '-n',
        '--num',
        type=int,
        default=None,
        help='Output file name'
    )
    args = parser.parse_args()
    main(args)
