import streamlit as st
import csv
import xml.etree.ElementTree as arvore
import glob

# Configuração visual da página
st.set_page_config(page_title="Analisador de Sanções AML", page_icon="🛡️", layout="wide")

st.title("🛡️ Analisador de Sanções AML / Compliance")
st.caption("Triagem automática de mensagens XML contra lista de sanções")

# 1. Carregar lista de sanções (mesma lógica do teu código)
lista_sancoes = []
with open("lista sancoes.csv", mode="r", encoding="utf-8") as ficheiro:
    leitor = csv.DictReader(ficheiro)
    for linha in leitor:
        lista_sancoes.append(linha)

ficheiro_xml = sorted(glob.glob("*.xml"))

# Memória de navegação do Streamlit (substitui o ciclo 'for' e o 'cls' da consola)
if "indice" not in st.session_state:
    st.session_state.indice = 0
if "historico" not in st.session_state:
    st.session_state.historico = []

# Barra de progresso no topo
total_ficheiros = len(ficheiro_xml)
if total_ficheiros > 0:
    st.progress(st.session_state.indice / total_ficheiros)

# 2. Analisar um ficheiro de cada vez
if st.session_state.indice < total_ficheiros:
    nome_ficheiro = ficheiro_xml[st.session_state.indice]
    dados_xml = arvore.parse(nome_ficheiro)
    raiz = dados_xml.getroot()

    # Procurar MsgId (mesma lógica)
    msg_id = "Não encontrado"
    for elemento in raiz.iter():
        if elemento.tag.split("}")[-1] == "MsgId" and elemento.text:
            msg_id = elemento.text.strip()
            break

    # Cabeçalho visual do ficheiro atual
    col_info1, col_info2, col_info3 = st.columns(3)
    col_info1.metric("Ficheiro em Análise", nome_ficheiro)
    col_info2.metric("MsgId", msg_id)
    col_info3.metric("Progresso", f"{st.session_state.indice + 1} de {total_ficheiros}")

    st.divider()

    # Procurar Hits sem repetição (exatamente a tua lógica)
    hits_vistos = set()
    hits_encontrados = []

    for elemento in raiz.iter():
        etiqueta = elemento.tag.split("}")[-1]
        texto = elemento.text.strip() if elemento.text else ""

        if texto != "":
            for linha in lista_sancoes:
                if texto == linha["Nome_ou_Pais"] or texto == linha["Codigo_ID"]:
                    chave_hit = (linha["Nome_ou_Pais"], linha["Codigo_ID"])
                    if chave_hit not in hits_vistos:
                        hits_vistos.add(chave_hit)
                        hits_encontrados.append(linha)

    # Apresentação visual dos Hits
    st.subheader(f"🚨 Alertas Detetados ({len(hits_encontrados)})")

    if len(hits_encontrados) == 0:
        st.success("✅ Nenhum hit encontrado nesta mensagem.")
    else:
        for hit in hits_encontrados:
            risco = hit["Risco"]
            if risco == "Critico":
                cor_risco = "🔴"
            elif risco == "Alto":
                cor_risco = "🟠"
            else:
                cor_risco = "🟡"

            with st.container(border=True):
                c1, c2, c3 = st.columns([2, 2, 1])
                c1.markdown(f"**Nome / País:** {hit['Nome_ou_Pais']}")
                c2.markdown(f"**Código ID:** `{hit['Codigo_ID']}`")
                c3.markdown(f"**Risco:** {cor_risco} **{risco}**")
                st.caption(f"ℹ️ **Descritivo:** {hit['Descritivo']}")

    st.divider()

    # Parecer do Analista (substitui os inputs do terminal)
    st.subheader("✍️ Parecer do Analista")
    nota_analise = st.text_area(
        "Observações da análise:",
        placeholder="Escreva aqui a justificação para fechar ou escalar o alerta...",
        key=f"nota_{st.session_state.indice}"
    )

    col_btn1, col_btn2, _ = st.columns([1, 1, 4])

    if col_btn1.button("✅ Fechar", type="primary", use_container_width=True):
        st.session_state.historico.append({
            "Ficheiro": nome_ficheiro,
            "MsgId": msg_id,
            "Hits": len(hits_encontrados),
            "Decisão": "Fechado",
            "Observações": nota_analise
        })
        st.session_state.indice += 1
        st.rerun()

    if col_btn2.button("🚨 Escalar", use_container_width=True):
        st.session_state.historico.append({
            "Ficheiro": nome_ficheiro,
            "MsgId": msg_id,
            "Hits": len(hits_encontrados),
            "Decisão": "Escalado",
            "Observações": nota_analise
        })
        st.session_state.indice += 1
        st.rerun()

# Ecrã final quando todos os ficheiros foram analisados
else:
    st.success("🎉 Análise concluída! Todos os ficheiros XML foram processados.")
    st.subheader("📋 Resumo das Decisões do Analista")
    st.dataframe(st.session_state.historico, use_container_width=True)

    if st.button("🔄 Reiniciar Análise"):
        st.session_state.indice = 0
        st.session_state.historico = []
        st.rerun()
