![Big Data](https://www.dasca.org/content/Images/main/insights-era.gif)

# 📊 AnimeList Dataset - Otimização de Memória  

Esse projeto tem como objetivo **trabalhar com o dataset de usuários e listas de animes** disponibilizado no Kaggle:  
🔗 [User AnimeList Dataset](https://www.kaggle.com/datasets/tavuksuzdurum/user-animelist-dataset/code)  

A ideia principal foi **quebrar a Big Data em partes menores**, permitindo processar as informações sem consumir tanta **RAM**. Isso é super útil quando precisamos analisar grandes volumes de dados em máquinas que não têm tanta memória disponível. 🚀  

---

## ⚡ O que foi feito?  

- 📥 Download do dataset original no Kaggle.  
- ✂️ Fragmentação em **múltiplos arquivos menores**, para facilitar o carregamento.  
- 💾 Redução no consumo de memória durante a manipulação.  
- 🔍 Mantida a possibilidade de análise incremental (carregar só o que for necessário).  

---

## 🔧 Tecnologias & Ferramentas  

- **Python** 🐍 para manipulação dos dados  
- **Pandas** para tratamento e fragmentação  
- **Jupyter Notebook** para experimentação e análises  

---

## 🎯 Benefícios da Abordagem  

✅ Processamento mais leve em máquinas com pouca RAM  
✅ Melhor organização do dataset  
✅ Facilidade para análises parciais ou testes rápidos  

---

## 📌 Exemplo de Uso  

Carregar apenas um pedaço do dataset:  

```python
import pandas as pd

# Carregar apenas um fragmento
df = pd.read_csv("anime_fragment_1.csv")

print(df.head())
📚 Fonte
Dataset original: Kaggle - User AnimeList Dataset
