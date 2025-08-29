import csv
import os

out_prefix = "out_sort/output_"
num_files = 0

for nome_arquivo in os.listdir(path="./output"):
    data = []
    with open ("output/"+ nome_arquivo) as f:
        reader = csv.reader(f)
        for i, row in enumerate (reader):
            data.append((int(row[1]),row))
            
    arquivo_temp = open(out_prefix + str(num_files),'w')
    data = sorted(data)
    for index, row in data:
        line =','.join(row)+'\n'
        arquivo_temp.write(line)
    arquivo_temp.close
