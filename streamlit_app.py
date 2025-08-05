import cohere
import streamlit as st

st.title("Cohere Clone")

# Fetch Cohere API key from Streamlit secrets
cohere_api_key = st.secrets["api_key"]

# Initialize Cohere client with API key
co = cohere.Client(api_key=cohere_api_key)

# Initialize session state variables if they don't exist
if "cohere_model" not in st.session_state:
    st.session_state["cohere_model"] = "command-r-plus"

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing messages in the chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input prompt
if prompt := st.chat_input("You: "):
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add user message to session state
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Get assistant's response from Cohere
    with st.spinner("Assistant is typing..."):
        stream = co.chat_stream(
            model=st.session_state["cohere_model"],
            message=prompt,
            temperature=0.3,
            prompt_truncation='AUTO',
            connectors=[{"id": "web-search"}]
        )
            

        assistant_response = ""
        # Process each event in the stream
        for event in stream:
            if event.event_type == "text-generation":
                assistant_response += event.text.strip() + " "

                # Display assistant's response
        with st.chat_message("assistant"):
            st.markdown(assistant_response.strip())

        # Add assistant message to session state
        st.session_state.messages.append({"role": "assistant", "content": assistant_response.strip()})


