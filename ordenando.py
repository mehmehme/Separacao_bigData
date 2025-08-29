import csv
import os

arquivo_entrada = "database/ratings.csv"

def dividir_csv(arquivo_entrada):
    
    block_size = 10
    arquivo_out = "output/out_"
    
    num_files = 0
    
    with open(arquivo_entrada, 'r', newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        
        arquivo_temp = open(arquivo_out + str(num_files), 'w')
        for i, row in enumerate(reader):
            
            arquivo_temp.write(','.join(row)+"\n")
            
            if (i+1) % block_size == 0:
                num_files += 1
                arquivo_temp.close()
                if num_files < 3:
                    arquivo_temp = open(arquivo_out + str(num_files), 'w')
                else:
                    break
dividir_csv(arquivo_entrada)

