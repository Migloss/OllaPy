import streamlit as st
import ollama
from pathlib import Path

st.set_page_config(
    page_title="OllaPy", page_icon="",
    layout="centered", initial_sidebar_state="expanded"
)

st.html(Path(__file__).parent / "style.css")
client = ollama.Client(host="http://127.0.0.1:11434")

st.session_state.setdefault("chats", {"Chat 1": []})
st.session_state.setdefault("current_chat", "Chat 1")

with st.sidebar:
    st.markdown("## OllaPy")

    if st.button("New chat", icon=":material/add:", type="primary", width="stretch"):
        name = f"Chat {len(st.session_state.chats) + 1}"
        st.session_state.chats[name] = []
        st.session_state.current_chat = name
        st.rerun()

    st.caption("CONVERSATIONS")

    with st.container(key="chat_history"):
        for name in reversed(list(st.session_state.chats)):
            active = name == st.session_state.current_chat
            if st.button(name, icon=":material/chat_bubble_outline:",
                         key=f"btn_{name}", width="stretch",
                         type="primary" if active else "tertiary"):
                st.session_state.current_chat = name
                st.rerun()

    st.divider()
    st.caption("MODEL")

    try:
        models = [m.model for m in client.list().models if m.model]
        online = True
    except Exception as e:
        models, online = [], False
        st.error(f"Connection failed: {e}")

    selected_model = st.selectbox("AI Model", models,
        label_visibility="collapsed", placeholder="No models available")

    with st.container(key="sidebar_footer"):
        st.markdown("🟢 Ollama connected" if online else "🔴 Ollama offline")

history = st.session_state.chats[st.session_state.current_chat]

def display_message(msg):
    with st.chat_message(msg["role"]):
        if msg.get("filename"):
            st.caption(f"📎 {msg['filename']}")
        for image in msg.get("images", []):
            st.image(image, width=250)
        st.markdown(msg["content"])

for msg in history:
    display_message(msg)

submission = st.chat_input(
    "Message OllaPy...", accept_file=True,
    file_type=["txt", "pdf", "png", "jpg", "jpeg"],
    disabled=not selected_model
)

if submission is not None and selected_model:
    file = submission.files[0] if submission.files else None
    prompt = submission.text.strip()

    if not prompt and file is None:
        st.stop()

    prompt = prompt or "Analyze the attached file."
    msg = {"role": "user", "content": prompt}

    if file is not None:
        msg["filename"] = file.name
        try:
            if file.type.startswith("image/"):
                msg["images"] = [file.getvalue()]

            elif file.type == "text/plain":
                text = file.getvalue().decode("utf-8", errors="replace")
                msg["api_content"] = f"File content:\n{text}\n\nQuestion: {prompt}"

            elif file.type == "application/pdf":
                import pypdf
                text = "\n\n".join(
                    p.extract_text() or "" for p in pypdf.PdfReader(file).pages
                )
                if not text.strip():
                    st.error("No readable text found in the PDF.")
                    st.stop()
                msg["api_content"] = f"PDF content:\n{text}\n\nQuestion: {prompt}"

        except Exception as e:
            st.error(f"Failed to read the file: {e}")
            st.stop()

    history.append(msg)
    display_message(msg)

    messages = [
        {"role": m["role"], "content": m.get("api_content", m["content"]),
         **({"images": m["images"]} if m.get("images") else {})}
        for m in history
    ]

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                response = client.chat(
                    model=selected_model, messages=messages, stream=True
                )
                answer = st.write_stream(
                    chunk.message.content or "" for chunk in response
                )

            history.append({"role": "assistant", "content": answer})

        except Exception as e:
            st.error(f"Failed to generate a response: {e}")
