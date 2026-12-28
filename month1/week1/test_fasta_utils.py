import os
import pytest
from fasta_utils import read_fasta, gc_content


def test_gc_content_all_gc():
    assert gc_content("GGCC") == 1.0


def test_gc_content_no_gc():
    assert gc_content("ATAT") == 0.0


def test_gc_content_empty():
    assert gc_content("") == 0.0


def test_gc_content_lowercase():
    assert gc_content("ggcc") == 1.0


def test_read_fasta_missing_file():
    result = read_fasta("does_not_exist.fasta")
    assert result == {}


def test_read_fasta_real_file():
    seqs = read_fasta("sirt1.fasta")
    assert len(seqs) == 1
    header, seq = next(iter(seqs.items()))
    assert len(seq) > 1000
    assert not header.startswith(">")

def test_read_fasta_multiple_records(tmp_path):
    content = ">seq1\nACGT\n>seq2\nGGCC\n"
    f = tmp_path / "mini.fasta"
    f.write_text(content)

    seqs = read_fasta(str(f))
    assert len(seqs) == 2
    assert seqs["seq1"] == "ACGT"
    assert seqs["seq2"] == "GGCC"

def test_read_fasta_multiline_sequence(tmp_path):
    content = ">seq1\nACGT\nACGT\nGGCC\n"
    f = tmp_path / "multi.fasta"
    f.write_text(content)

    seqs = read_fasta(str(f))
    assert seqs["seq1"] == "ACGTACGTGGCC"