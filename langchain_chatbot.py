import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import AIMessage, HumanMessage, SystemMessage
from langchain.prompts import PromptTemplate

# Initial configuration
st.set_page_config(page_title="LangChain Chatbot", page_icon="🤖")
st.title("🤖 LangChain Chatbot")
st.markdown("Write something to start!")

with st.sidebar:
    st.header("Settings")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.5, 0.1)
    model_name = st.selectbox("Model", ["gpt-3.5-turbo", "gpt-4", "gpt-4o-mini"])
    
    # Recreate the model with new parameters
    chat_model = ChatOpenAI(model=model_name, temperature=temperature)

# Initialize message history in session_state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Create prompt template with specific behavior
prompt_template = PromptTemplate(
    input_variables=["message", "history"],
    template="""You are a helpful and friendly assistant called ChatBot Pro.

Conversation history:
{history}

Respond clearly and concisely to the following question: {message}"""
)

# Create chain using LCEL (LangChain Expression Language)
chain = prompt_template | chat_model

# Render existing message history
for msg in st.session_state.messages:
    if isinstance(msg, SystemMessage):
        continue  # do not show system messages to the user
    
    role = "assistant" if isinstance(msg, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(msg.content)

if st.button("🗑️ New conversation"):
    st.session_state.messages = []
    st.rerun()

# User input
question = st.chat_input("Write your message:")

if question:
    # Show and store user message
    with st.chat_message("user"):
        st.markdown(question)
    
    # Generate and display assistant response
    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""

            # Streaming the response
            for chunk in chain.stream({"message": question, "history": st.session_state.messages}):
                full_response += chunk.content
                response_placeholder.markdown(full_response + "▌")
            
            response_placeholder.markdown(full_response)
        
        st.session_state.messages.append(HumanMessage(content=question))
        st.session_state.messages.append(AIMessage(content=full_response))
        
    except Exception as e:
        st.error(f"Error generating response: {str(e)}")
        st.info("Verify that your OpenAI API Key is configured correctly.")