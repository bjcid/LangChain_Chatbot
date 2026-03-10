# 🤖 LangChain Streamlit Chatbot

A simple conversational chatbot built with **Streamlit**, **LangChain**, and **OpenAI models**.  
This project demonstrates how to create an interactive chat interface with streaming responses and conversation memory using the **LangChain Expression Language (LCEL)**.

The chatbot allows users to interact with different OpenAI models and adjust model temperature directly from the interface.

---

## 🚀 Features

- 💬 Interactive chat interface built with Streamlit
- 🧠 Conversation memory using LangChain message history
- ⚡ Streaming responses in real time
- 🎛 Adjustable model temperature
- 🤖 Ability to select different OpenAI models
- 🧹 Reset conversation with a single button
- 🧩 Built using LangChain Expression Language (LCEL)

---

## 🛠 Technologies

- Python
- Streamlit
- LangChain
- OpenAI API

Main libraries used:

- streamlit
- langchain
- langchain-openai
- openai

---

## ⚡ Run the Application

Since we are using streamlit, you need to use the following command to start the chatbot: 

streamlit run langchain_chatbot.py

---

## 🔑 Configure OpenAI API Key

Dont forget to set your OpenAI API key and configure it in your PowerShell:

$env: OPENAI_API_KEY="your_api_key_here"
