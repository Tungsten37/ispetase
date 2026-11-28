from collections import Counter
from Bio import SeqIO
rec = SeqIO.read("data/A0A0K8P6T7.fasta", "fasta")
seq = str(rec.seq) 

counts = Counter(seq)
for aa, count in counts.items():
    print(f"{aa}: {count/len(seq)*100:.2f}%")