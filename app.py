
import streamlit as st

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Page configuration
st.set_page_config(
    page_title="New India  Chatbot",
    page_icon="🤖"
)

st.title("🤖 New India Chatbot")
st.caption("Powered by LangChain + Ollama + Llama 3.2")

# Initialize local LLM
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(
            content="You are a helpful AI assistant. "
                    "Answer in simple and clear language."
        )
    ]

# Display previous conversations
for message in st.session_state.messages:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# User input
question = st.chat_input("Ask me anything...")

if question:

    # Display user message
    with st.chat_message("user"):
        st.write(question)

    # Save user message
    st.session_state.messages.append(
        HumanMessage(content=question)
    )

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = llm.invoke(
                st.session_state.messages
            )

            answer = response.content

            st.write(answer)

    # Save AI response
    st.session_state.messages.append(
        AIMessage(content=answer)
    )

# Clear chat button
if st.sidebar.button("New Chat"):
    st.session_state.messages = [
        SystemMessage(
            content="You are a helpful AI assistant. "
                    "Answer in simple and clear language."
        )
    ]
    st.rerun()
