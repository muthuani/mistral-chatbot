# 🤖 Mistral Chatbot (POC)

A simple chatbot built with **Streamlit** and **Ollama** using the **Mistral** model.

# Install dependencies
pip install -r requirements.txt

# Install Ollama

Download and install Ollama from: https://ollama.ai

# Pull and start Ollama with Mistral

ollama pull mistral
ollama serve

# Run chatbot
streamlit run chatbot.py

# 💻 Usage

* Open http://localhost:8501 in your browser.

* Type your question in the input box.

* Get responses from the Mistral model via Ollama.


# 📝 Notes

* Ensure Ollama is running in the background before starting the Streamlit app.

* By default, it connects to http://localhost:11434.

