import streamlit as st

from pdf_loader import PDFLoader
from search import DocumentSearcher
from llm import LLMClient


# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="NimbusCart AI Assistant",
    page_icon="🛒",
    layout="wide"
)


# ----------------------------
# LOAD EVERYTHING ONCE
# ----------------------------
@st.cache_resource
def initialize_system():

    loader = PDFLoader()
    documents = loader.load_documents()

    searcher = DocumentSearcher(documents)

    llm = LLMClient()

    return documents, searcher, llm


documents, searcher, llm = initialize_system()


# ----------------------------
# SIDEBAR
# ----------------------------
with st.sidebar:

    st.title("📂 Policies")

    for doc in documents.keys():
        st.success(doc)

    st.divider()

    st.markdown("### ⚙️ Tech Stack")

    st.markdown("""
- Streamlit
- Groq
- SentenceTransformers
- FAISS
- PyPDF2
""")



# ----------------------------
# TITLE
# ----------------------------
st.title("🛒 NimbusCart Policy Assistant")

st.caption(
    "AI-powered RAG chatbot using Groq + Embeddings + FAISS"
)


# ----------------------------
# CHAT HISTORY
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ----------------------------
# USER INPUT
# ----------------------------
prompt = st.chat_input("Ask a question about company policies...")


if prompt:

    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant response
    with st.chat_message("assistant"):

        with st.spinner("Searching documents..."):

            result = searcher.search(prompt)

            if not result["found"]:

                answer = (
                    "I couldn't find that information "
                    "in the provided documents."
                )

                st.warning(answer)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            else:

                answer = llm.generate_answer(
                    question=prompt,
                    context=result["content"],
                    source_document=result["document"]
                )

                st.success(answer)

                st.markdown(
                    f"📄 **Source:** `{result['document']}`"
                )

                st.markdown(
                    f"🎯 **Similarity Score:** `{result['score']:.3f}`"
                )

                with st.expander(
                        "🔍 View Retrieved Context"):

                    st.write(result["content"])

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )