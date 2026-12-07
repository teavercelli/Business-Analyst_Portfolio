"""
Pagina web con la chat del Progetto 2.
Avvio:  streamlit run app.py   (poi si apre il browser da solo)
"""

import streamlit as st
from google.genai import errors

import rag

st.set_page_config(page_title="Assistente Colorificio Esempio", page_icon="🎨")
st.title("🎨 Assistente Colorificio Esempio")
st.caption("Chiedimi di spedizioni, pagamenti, resi, garanzie, prodotti o del negozio.")

with st.sidebar:
    st.header("Esempi di domande")
    st.markdown(
        "- Quanto costa la spedizione?\n"
        "- Posso restituire una vernice colorata?\n"
        "- Quanta vernice mi serve per 30 m² di pareti?\n"
        "- Il trapano fora il cemento?\n"
        "- Siete aperti il sabato?"
    )
    st.header("Documenti che conosco")
    for file in sorted(rag.CARTELLA_DOCUMENTI.glob("*.md")):
        st.markdown(f"- {file.stem.replace('_', ' ').capitalize()}")


@st.cache_resource  # prepara client e archivio una sola volta, non a ogni messaggio
def prepara():
    client = rag.crea_client()
    return client, rag.carica_o_crea_indice(client)


client, pezzi = prepara()

if "messaggi" not in st.session_state:
    st.session_state.messaggi = []  # la "memoria" della conversazione


def mostra_fonti(trovati):
    with st.expander("Pezzi di documento usati per rispondere"):
        for p in trovati:
            st.markdown(f'**{p["documento"]} – {p["sezione"]}** (somiglianza {p["somiglianza"]})')
            st.caption(p["testo"])


for messaggio in st.session_state.messaggi:
    with st.chat_message(messaggio["ruolo"]):
        st.markdown(messaggio["testo"])
        if messaggio.get("fonti"):
            mostra_fonti(messaggio["fonti"])

domanda = st.chat_input("Scrivi la tua domanda...")
if domanda:
    with st.chat_message("user"):
        st.markdown(domanda)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Cerco nei documenti..."):
                testo, trovati = rag.rispondi(client, pezzi, domanda, st.session_state.messaggi)
        except errors.APIError as e:
            st.error("Il servizio AI non risponde (quota gratuita esaurita o servizio occupato). Riprova tra poco.")
            st.stop()
        st.markdown(testo)
        mostra_fonti(trovati)

    st.session_state.messaggi.append({"ruolo": "user", "testo": domanda})
    st.session_state.messaggi.append({"ruolo": "assistant", "testo": testo, "fonti": trovati})
