#marvin on 21/12/26
#read FASTA file, check ratio of GC bases and absolute amount of N

import requests
from Bio import SeqIO
from io import StringIO
from pathlib import Path

#returns the ratio of G and C bases in the sequence and the absolute amount of N
#where N is a "wildcard" following IUPAC codes
# count(G) + count(C) / count(A) + count(T) + count(N)
def calculate_n_and_gc(sequence):
    length = len(sequence)

    if length == 0:
        return (0, 0) #maybe handle this separately

    gc = 0
    n = 0

    for base in sequence:
        if base == "G" or base == "C":
            gc += 1

        elif base == "N":
            n += 1

        else:
            continue


    #calculate ratio and round to 3 decimal points
    gc_ratio = gc / length
    gc_ratio = round(gc_ratio, 3)

    return gc_ratio, n


#reads fasta file, saves it locally and calls GC ratio / amount N function on each seq
def write_fasta(url):

    var_url = url

    response = requests.get(var_url)

    response.raise_for_status()

    with open("../data/orchid.fasta", "w") as f:
        f.write(response.text)


def parse_fasta_text(text :str):
    records = []
    for record in SeqIO.parse(StringIO(text), "fasta"):
        gc,n = calculate_n_and_gc(record.seq)

        records.append({
            "id": record.id,
            "description": record.description,
            "length": len(record.seq),
            "gc": gc,
            "n": n,
        })

    return records

def parse_fasta(path : Path):
    return None #später noch fertig schreiben


