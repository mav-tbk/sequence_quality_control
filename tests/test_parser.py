from src.parser import calculate_n_and_gc, parse_fasta_text


def test_calculate_n_and_gc():
    assert calculate_n_and_gc("ACGT") == (0.5, 0)
    assert calculate_n_and_gc("NNNN") == (0, 4)


fasta_test = (">seq_01_baseline_orchid synthetic test contig 1\n"
        "ATGCGTAGCTGN")

def test_parse_fasta_text():
    records = parse_fasta_text(fasta_test)

    assert records[0]["id"] == "seq_01_baseline_orchid"
    assert records[0]["description"] == "seq_01_baseline_orchid synthetic test contig 1"
    assert records[0]["length"] == 12
    assert records[0]["n"] == 1
    assert records[0]["gc"] == 0.5