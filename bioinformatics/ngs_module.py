
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

def analyze_sequence(path):
    record = next(SeqIO.parse(path,"fasta"))
    seq = record.seq

    gc = gc_fraction(seq)*100
    protein = seq.translate()
    variant = "CGT" in str(seq)

    return {
        "sequence": str(seq),
        "gc_content": round(gc,2),
        "protein": str(protein),
        "variant": variant
    }
