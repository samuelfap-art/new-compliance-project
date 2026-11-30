
import csv  #importa o csv
import xml.etree.ElementTree as arvore  #importar o xml 


#guarda na memoria, as ações do codigo das linhas abaixo
lista_sancoes = []

with open("lista sancoes.csv", mode ="r", encoding ="utf-8") as ficheiro:   #abre lista_sancoes.csv com a variavel nomeada ficheiro, em modo de leitura, com dictionario encoding para não dar erros a ler "são"
    
    leitor = csv.DictReader(ficheiro)#guarda primeira linha do csv como etiquetas e le por ordem o que está organizado por coluna
    for linha in leitor:
        lista_sancoes.append(linha) #guarda na memoria da lista_sancoes o que leu na linha


#le xml e cruza com a lista  
dados_xml = arvore.parse("sepa.xml")  #variavek dados_xml toma o nome arvore que vai analisar/.parse o ficheiro sepa.xml e coloca numa caixa    
raiz = dados_xml.getroot()   #raiz toma o dados_xml e o getroot entra na analise feita pelo parse

for elemento in raiz.iter():    #o iter vai fazer um scan do que está na raiz, ciclo que vai percorrer todas as etiquetas do XML, e guarda dentro de elemento
 etiqueta = elemento.tag.split("}")[-1]  #elemento.tag lê o nome da etiqueta, o .split("}")  separa aquilo que o python lê depois de } o -1, fica apenas com a última parte depois do corte e deixa apenas Nm
 
 texto = elemento.text.strip() if elemento.text else ""   #elemento.text: Lê o conteúdo escrito dentro da etiqueta <Nm>John Mendes</Nm>  .strip(): Limpa espaços em branco, if elemento.text else "" se a etiqueta tiver texto, senao avança
 
 if texto!= "":
   for linha in lista_sancoes:
      if texto == linha ["Nome_ou_Pais"] or texto == linha ["Codigo_ID"]:
     
        print("Hits:")
        print("Hit em Nome/Pais:", linha["Nome_ou_Pais"])  #imprime o que está dentro da linha "Nome_ou_Pais"
        print("Hit em Codigo ID:", linha["Codigo_ID"])
        print("Risco:", linha["Risco"])
        print("-------------------------")
