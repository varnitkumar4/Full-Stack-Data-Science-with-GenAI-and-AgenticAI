import os
import re
import streamlit as st

st.set_page_config(
    page_title="Transcript RAG Studio",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)


try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# UI

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

    :root {
      --ink:#edf2ff; --muted:#9aa8c2; --line:rgba(157,177,214,.16);
      --teal:#62d6c5;
    }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp {
      background:
        radial-gradient(ellipse at 12% 0%, rgba(86,108,210,.19), transparent 34%),
        radial-gradient(ellipse at 90% 12%, rgba(43,190,174,.10), transparent 28%),
        #080e1a;
      color:var(--ink);
    }
    [data-testid="stHeader"] { background:transparent; }
    [data-testid="stSidebar"] {
      background:linear-gradient(180deg,#101a2c 0%,#0b1322 100%);
      border-right:1px solid var(--line);
    }
    .block-container { padding-top:2rem; max-width:1200px; }
    h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; letter-spacing:-.03em; }
    .hero {
      padding:1.8rem 2rem; border:1px solid var(--line); border-radius:22px;
      background:linear-gradient(115deg,rgba(27,42,70,.95),rgba(16,31,48,.78));
      box-shadow:0 18px 55px rgba(0,0,0,.22); margin-bottom:1.8rem;
    }
    .eyebrow { color:var(--teal); font-size:.76rem; font-weight:700;
      letter-spacing:.16em; text-transform:uppercase; }
    .hero h1 { font-size:2.35rem; margin:.4rem 0 .5rem; color:#f4f7ff; }
    .hero p { color:#aebbd2; margin:0; max-width:760px; line-height:1.7; }
    .panel {
      background:rgba(19,29,49,.78); border:1px solid var(--line);
      border-radius:18px; padding:1.25rem 1.4rem; margin:1rem 0;
    }
    .metric {
      background:rgba(20,33,54,.78); border:1px solid var(--line);
      padding:1rem 1.1rem; border-radius:15px;
    }
    .metric-label { color:var(--muted); font-size:.78rem; }
    .metric-value { color:#f4f7ff; font-family:'Space Grotesk'; font-size:1.45rem;
      font-weight:700; margin-top:.25rem; overflow-wrap:anywhere; }
    .small-muted { color:var(--muted); font-size:.9rem; line-height:1.6; }
    .stTextInput input, .stTextArea textarea {
      background:#101b2d !important; color:#eef3ff !important;
      border:1px solid rgba(157,177,214,.22) !important; border-radius:11px !important;
    }
    .stButton button, .stFormSubmitButton button {
      background:linear-gradient(100deg,#8293ff,#5d77e8) !important;
      color:white !important; border:0 !important; border-radius:11px !important;
      font-weight:700 !important; min-height:2.8rem; padding:0 1.2rem;
      box-shadow:0 8px 24px rgba(93,119,232,.22);
    }
    .stButton button:hover, .stFormSubmitButton button:hover { filter:brightness(1.08); }
    [data-testid="stExpander"] {
      border:1px solid var(--line); border-radius:13px; background:rgba(16,27,45,.55);
    }
    div[data-testid="stAlert"] { border-radius:12px; }
    footer { visibility:hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)



with st.sidebar:
    st.markdown("## ◈ RAG Studio")
    st.caption("YouTube transcript question answering")
    st.markdown("---")
    st.markdown("### How it works")
    st.markdown(
        """
        <div class="small-muted">
        <p>01 &nbsp; Load a YouTube transcript</p>
        <p>02 &nbsp; Ask a question</p>
        <p>03 &nbsp; Review the grounded answer</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("---")
    st.caption("API credentials are read from your local `.env` file.")

st.markdown(
    """
    <div class="hero">
      <div class="eyebrow">Retrieval augmented generation · LangChain</div>
      <h1>Transcript RAG Studio</h1>
      <p>Turn a YouTube video into a searchable knowledge source.
      Ask questions and get answers grounded in its transcript.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.info(
    """
    **Language Support**

    This application supports English, Hindi, Spanish, and French.

    **Important:** The transcript will be extracted in the available
    subtitle language of the YouTube video. No automatic translation
    is performed.
    """
)

st.markdown("### 01 · Connect your YouTube video")
st.markdown(
    '<p class="small-muted">Paste a YouTube link or video ID to load its English transcript.</p>',
    unsafe_allow_html=True,
)

with st.form("source_form", clear_on_submit=False):
    video_input = st.text_input(
        "YouTube video URL or ID",
        placeholder="https://www.youtube.com/watch?v=XXXXXXXXXXX",
    )
    load_source = st.form_submit_button("Load transcript  →", use_container_width=True)


def extract_video_id(value: str) -> str:
    value = value.strip()
    match = re.search(
        r"(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([A-Za-z0-9_-]{11})",
        value,
    )
    if match:
        return match.group(1)
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", value):
        return value
    raise ValueError("Enter a valid YouTube URL or an 11-character video ID.")


def fetch_transcript(video_id: str) -> str:
    # Import only when the user requests transcript extraction.
    from youtube_transcript_api import YouTubeTranscriptApi

    api = YouTubeTranscriptApi()
    transcript_list = api.fetch(video_id, languages=["en", "hi", "es", "fr"])
    transcript = " ".join(item.text for item in transcript_list)
    if not transcript.strip():
        raise ValueError("The fetched transcript is empty.")
    return transcript


def build_rag_chain(transcript: str):
    # Lazy imports prevent missing LangChain packages from blanking the UI.
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from langchain_openrouter import ChatOpenRouter
    from langchain_community.vectorstores import FAISS
    from langchain_core.prompts import PromptTemplate
    from langchain_mistralai import MistralAIEmbeddings
    from langchain_core.runnables import (
        RunnableParallel,
        RunnablePassthrough,
        RunnableLambda,
    )
    from langchain_core.output_parsers import StrOutputParser

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    chunks = splitter.create_documents([transcript])
    if not chunks:
        raise ValueError("No text chunks were created from this transcript.")

    embeddings = MistralAIEmbeddings(model="mistral-embed")
    vector_store = FAISS.from_documents(chunks, embeddings)
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 2},
    )

    prompt = PromptTemplate(
        template="""
      You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      If the context is insufficient, just say you don't know.

      {context}
      Question: {question}
    """,
        input_variables=["context", "question"],
    )

    def format_docs(retrieved_docs):
        return "\n\n".join(doc.page_content for doc in retrieved_docs)

    parallel_chain = RunnableParallel(
        {
            "context": retriever | RunnableLambda(format_docs),
            "question": RunnablePassthrough(),
        }
    )
    parser = StrOutputParser()
    llm = ChatOpenRouter(
        model="baidu/ernie-5.5-flash-preview:free",
        temperature=0.2,
    )
    main_chain = parallel_chain | prompt | llm | parser
    return main_chain, retriever, len(chunks)


if load_source:
    try:
        video_id = extract_video_id(video_input)
        with st.spinner("Fetching YouTube transcript..."):
            transcript_text = fetch_transcript(video_id)
        st.session_state["video_id"] = video_id
        st.session_state["transcript"] = transcript_text
        st.session_state.pop("chunk_count", None)
        st.success("Transcript loaded successfully.")
    except ImportError as exc:
        st.error(
            "A required package is missing. Run `pip install -r requirements.txt` "
            f"and restart Streamlit. Details: {exc}"
        )
    except Exception as exc:
        st.error(f"Could not load transcript: {exc}")


if "transcript" in st.session_state:
    transcript_text = st.session_state["transcript"]

    st.markdown("### Source overview")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            f'<div class="metric"><div class="metric-label">Video ID</div>'
            f'<div class="metric-value" style="font-size:1.05rem">{st.session_state["video_id"]}</div></div>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f'<div class="metric"><div class="metric-label">Transcript characters</div>'
            f'<div class="metric-value">{len(transcript_text):,}</div></div>',
            unsafe_allow_html=True,
        )
    with col3:
        count = st.session_state.get("chunk_count", "Not indexed yet")
        st.markdown(
            f'<div class="metric"><div class="metric-label">Text chunks</div>'
            f'<div class="metric-value" style="font-size:1.05rem">{count}</div></div>',
            unsafe_allow_html=True,
        )

    with st.expander("Preview transcript"):
        preview = transcript_text[:5000]
        st.write(preview + ("..." if len(transcript_text) > 5000 else ""))

    st.markdown("### 02 · Ask your question")
    with st.form("question_form", clear_on_submit=False):
        question = st.text_area(
            "Your question",
            placeholder="Example: What are the main ideas discussed in this video?",
            height=110,
        )
        ask = st.form_submit_button("Generate answer  →", use_container_width=True)

    if ask:
        if not question.strip():
            st.warning("Please enter a question.")
        elif not os.getenv("MISTRAL_API_KEY"):
            st.error("MISTRAL_API_KEY is missing. Add it to your `.env` file.")
        elif not os.getenv("OPENROUTER_API_KEY"):
            st.error("OPENROUTER_API_KEY is missing. Add it to your `.env` file.")
        else:
            try:
                with st.spinner("Creating embeddings, retrieving context and generating your answer..."):
                    chain, retriever, chunk_count = build_rag_chain(transcript_text)
                    answer = chain.invoke(question.strip())
                    retrieved_docs = retriever.invoke(question.strip())
                    st.session_state["chunk_count"] = chunk_count

                st.markdown("### Answer")
                st.markdown(
                    '<div class="panel">',
                    unsafe_allow_html=True,
                )
                st.write(answer)
                st.markdown("</div>", unsafe_allow_html=True)

                st.markdown("### Retrieved transcript passages")
                st.caption(f"{len(retrieved_docs)} relevant passages retrieved.")
                for index, doc in enumerate(retrieved_docs, start=1):
                    with st.expander(f"Passage {index}"):
                        st.write(doc.page_content)
            except ImportError as exc:
                st.error(
                    "A required LangChain package is missing. Install the requirements "
                    f"and restart Streamlit. Details: {exc}"
                )
            except Exception as exc:
                st.error(f"RAG pipeline failed: {type(exc).__name__}: {exc}")
else:
    st.markdown(
        """
        <div class="panel">
          <h3 style="margin-top:0">Your workspace is ready</h3>
          <p class="small-muted">Start by loading a YouTube transcript above.
          Once it is loaded, the question panel will appear here.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    '<p class="small-muted" style="text-align:center;margin-top:2.5rem">'
    'Built with Streamlit · LangChain · Mistral · FAISS · OpenRouter</p>',
    unsafe_allow_html=True,
)
