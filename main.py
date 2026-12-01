import csv  #importa o csv
import xml.etree.ElementTree as arvore  #importar o xml 
import os
import glob

#guarda na memoria, as ações do codigo das linhas abaixo
lista_sancoes = []

with open("lista sancoes.csv", mode ="r", encoding ="utf-8") as ficheiro:   #abre lista_sancoes.csv com a variavel nomeada ficheiro, em modo de leitura, com dictionario encoding para não dar erros a ler "são"
    
    leitor = csv.DictReader(ficheiro)#guarda primeira linha do csv como etiquetas e le por ordem o que está organizado por coluna
    for linha in leitor:
        lista_sancoes.append(linha) #guarda na memoria da lista_sancoes o que leu na linha

ficheiro_xml = glob.glob("*.xml")   #Lista para percorrer os dois ficheiros XML

for nome_ficheiro in ficheiro_xml:
    dados_xml = arvore.parse(nome_ficheiro)
    raiz = dados_xml.getroot()
    
    msg_id = "Não encontrado"  #ADICIONADO: Procura o MsgId antes de procurar os hits
    for elemento in raiz.iter():
        if elemento.tag.split("}")[-1] == "MsgId" and elemento.text:
            msg_id = elemento.text.strip()
            break
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print(f"\n==========================================")
    print(f"Ficheiro: {nome_ficheiro} | MsgId: {msg_id}")
    print(f"==========================================")
    
    hits_vistos = set()


    for elemento in raiz.iter():    #o iter vai fazer um scan do que está na raiz, ciclo que vai percorrer todas as etiquetas do XML, e guarda dentro de elemento
     etiqueta = elemento.tag.split("}")[-1]  #elemento.tag lê o nome da etiqueta, o .split("}")  separa aquilo que o python lê depois de } o -1, fica apenas com a última parte depois do corte e deixa apenas Nm
     
     texto = elemento.text.strip() if elemento.text else ""   #elemento.text: Lê o conteúdo escrito dentro da etiqueta <Nm>John Mendes</Nm>  .strip(): Limpa espaços em branco, if elemento.text else "" se a etiqueta tiver texto, senao avança
     
     if texto!= "":
       for linha in lista_sancoes:
          if texto == linha ["Nome_ou_Pais"] or texto == linha ["Codigo_ID"]:
              
           chave_hit = (linha["Nome_ou_Pais"], linha["Codigo_ID"])
           if chave_hit not in hits_vistos:
            hits_vistos.add(chave_hit)
            print("Hit em Nome/Pais:", linha["Nome_ou_Pais"])  #imprime o que está dentro da linha "Nome_ou_Pais"
            print("Hit em Codigo ID:", linha["Codigo_ID"])
            print("Risco:", linha["Risco"])
            print("Descritivo:", linha["Descritivo"])
            print("-------------------------")
            
    print("\n--- Parecer do Analista ---")
    nota_analise = input("Observações da análise: ")
    
    while True:
        decisao = input("Decisão [1 - Fechar | 2 - Escalar]: ").strip()
        if decisao == "1":
            status_final = "Fechado"
            break
        elif decisao == "2":
            status_final = "Escalado"
            break
        else:
            print("Decisão inválida")
            
    print(f"\n[Registo] Ficheiro '{nome_ficheiro}' ({msg_id}) marcado como: {status_final}")
    print(f"[Nota] {nota_analise}")
    input("\nClique em enter para analisar o proximo ficheiro...")
