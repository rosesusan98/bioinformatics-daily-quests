#open and read file
with open("sars_cov2_genome.txt", "r")as file:genome_raw=file.read()
len(genome_raw)
# genome cleaning
genome_clean = genome_raw.replace("\n","").replace(" ","")
len(genome_clean)
# the splicing for mpro gene
# mpro gene starts from 10055th nucleotide to 10972
# splicing started from 10054,because counting in genetic file starts from 1 but in python, it starts from 0.
# splicing ends at 10972 because python spliices fron start(10054) TILL last(10972-not included)
mpro_gene= genome_clean[10054:10972]
len(mpro_gene)
mpro_gene_counts={'A':mpro_gene.count('A'), 'G': mpro_gene.count('G'), 'C':mpro_gene.count('C'), 'T':mpro_gene.count('T')}
# Results
print("===Covid 19 Mpro Extraction Report===")
print(f"Sars_Cov_2 raw genome length:{len(genome_raw)}")
print(f"Sars_Cov_2 clean genome length:{len(genome_clean)}")
print (f"Mpro gene nucleotide length:{len(mpro_gene)} bases")
if len(mpro_gene)==918:
 print(f"Success!!!You have successfully isolated the Mpro gene")
else:
 print(f"Error. The length of the sequence isolated is {len(mpro_gene)} not 918.")
print (f"Mpro gene nucleotide count:{mpro_gene_counts}")