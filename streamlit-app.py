import streamlit as st

st.set_page_config(layout="wide", page_title="💬 AI assisted Jmeter script generator")

st.markdown(
    """
    <style>
    :root {
        --neon-cyan: #00f5ff;
        --neon-lime: #c6ff00;
        --blue-grey: #111827;
        --panel: #1b2638;
        --soft-text: #d6e2f0;
        --button-grey: #9ca3af;
        --button-hover: #d1d5db;
        --button-text: #111827;
    }

    .stApp {
        color: var(--soft-text);
        background:
            radial-gradient(ellipse at 10% 0%, #18334a 0%, transparent 42%),
            linear-gradient(135deg, #101725 0%, var(--blue-grey) 60%, #172235 100%);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #172235, #111827);
        border-right: 1px solid rgba(0, 245, 255, 0.28);
    }

    h1, h2, h3 {
        color: var(--neon-cyan) !important;
        text-shadow: 0 0 14px rgba(0, 245, 255, 0.3);
    }

    h1 {
        font-size: 2rem !important;
        line-height: 1.2;
    }

    label,
    p,
    [data-testid="stMarkdownContainer"] {
        color: var(--soft-text);
    }

    /* Upload area */
    [data-testid="stFileUploader"] section {
        color: #f1f5f9;
        background: var(--panel);
        border: 1px dashed var(--neon-cyan);
        border-radius: 12px;
    }

    [data-testid="stFileUploader"] section span,
    [data-testid="stFileUploader"] section small {
        color: #f1f5f9 !important;
    }

    /* Consistent grey styling for upload and download buttons */
    .stButton > button,
    [data-testid="stDownloadButton"] button,
    [data-testid="stFileUploader"] button {
        color: var(--button-text) !important;
        background: var(--button-grey) !important;
        border: 1px solid #d1d5db !important;
        border-radius: 10px;
        font-weight: 700;
        box-shadow: 0 0 10px rgba(209, 213, 219, 0.22) !important;
        transition: background-color 150ms ease, box-shadow 150ms ease,
            transform 150ms ease;
    }

    .stButton > button *,
    [data-testid="stDownloadButton"] button *,
    [data-testid="stFileUploader"] button * {
        color: var(--button-text) !important;
    }

    .stButton > button:hover,
    [data-testid="stDownloadButton"] button:hover,
    [data-testid="stFileUploader"] button:hover {
        color: var(--button-text) !important;
        background: var(--button-hover) !important;
        box-shadow: 0 0 16px rgba(209, 213, 219, 0.4) !important;
        transform: translateY(-1px);
    }

    /* Slider uses the same cyan accent as the headings and upload border */
    [data-testid="stSlider"] [data-baseweb="slider"] > div {
        background: #334155 !important;
        border-radius: 999px;
    }

    [data-testid="stSlider"] [data-baseweb="slider"] > div > div {
        background: var(--neon-cyan) !important;
        box-shadow: 0 0 10px rgba(0, 245, 255, 0.45);
    }

    [data-testid="stSlider"] [role="slider"] {
        background: var(--neon-cyan) !important;
        border: 2px solid #d6e2f0 !important;
        box-shadow: 0 0 12px rgba(0, 245, 255, 0.65);
    }

    [data-testid="stSlider"] [role="slider"]:focus {
        outline: 2px solid var(--neon-cyan) !important;
        outline-offset: 3px;
    }

    [data-testid="stChatInput"] textarea {
        color: var(--soft-text) !important;
        background: var(--panel) !important;
        border-color: rgba(0, 245, 255, 0.45) !important;
    }

    [data-testid="stChatInput"] textarea:focus {
        border-color: var(--neon-cyan) !important;
        box-shadow: 0 0 0 1px var(--neon-cyan),
            0 0 12px rgba(0, 245, 255, 0.2) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("AI assisted Jmeter script generator")

with st.sidebar:
    st.subheader("Workload Profile", divider="grey")
    st.write("## Upload and download :gear:")
    my_upload = st.file_uploader("Upload a Postman collection", type=["json"])
    users = st.slider("Users", min_value=1, max_value=400, value=5, step=1)
    rampup = st.slider("Rampup", min_value=1, max_value=3600, value=60, step=60)
    thinktime = st.slider(
        "Thinktime", min_value=1, max_value=1_000_000, value=5000, step=5000
    )
    pacing = st.slider(
        "Pacing", min_value=1, max_value=1_000_000, value=60000, step=100
    )


def download_script():
    pass


st.sidebar.button("Download Jmeter Script", on_click=download_script)

st.subheader("JMeter assistant", divider="grey")
st.caption(
    "Ask questions about your test plan or the uploaded Postman collection."
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hi! Upload a Postman collection in the sidebar, then ask me about "
                "your JMeter test setup. The chat interface is ready; connect an "
                "LLM backend to enable AI-generated responses."
            ),
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about your JMeter test plan…"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = (
        "Your message has been added to the conversation. To generate a tailored "
        "answer or JMeter script, connect this chat to an LLM backend."
    )
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)
