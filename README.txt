Here is the new `README.md` file.

-----

# Local Command-Line Chatbot

A local command-line chatbot built in Python using the Hugging Face `transformers` library. This project integrates a language model into a CLI environment and manages conversational context using a sliding window buffer.

-----

## Code Design

The project is organized into three modular Python files:

  * **`model_loader.py`**: Handles the loading of the Hugging Face model and tokenizer via the `pipeline` function.
  * **`chat_memory.py`**: Contains the `ChatMemory` class, which manages the conversation history as a list of dictionaries and implements the sliding window logic.
  * **`interface.py`**: The main entry point. It imports the `chatbot` and `ChatMemory`, runs the main `while` loop, and handles all user input and output.

-----

## Setup for Local Machine

### 1\. Dependencies

This project requires `transformers`, `torch`, and `hf_xet` for optimal model downloading.

You can install all dependencies using `pip`:

```bash
pip install transformers torch hf_xet
```

### 2\. How to Run

Once the dependencies are installed, run the main interface script from your terminal:

```bash
python interface.py
```

Type your message and press Enter to chat. To quit the chatbot, type `/exit` and press Enter.

-----

## Google Colab Notebook

A working prototype of this project, consolidated into a single Google Colab notebook, is available at the link below:

[**Open Colab Notebook**](https://colab.research.google.com/drive/1UVPkJnGmLZZUB4yyLDCADwDHxVvOEhvB?usp=sharing)

-----

## Sample Interaction

```
Chatbot is ready! Type '/exit' to end.
========================================
You: What is the capital of France?
Bot: The capital of France is Paris.
You: And what about Italy?
Bot: Italy's capital city is Rome, located in the Lazio region of Italy. was abolished in 476 AD by the Visigoths. The current capital of Italy is in Milan, which was formerly the capital of Lombardy..
You: /exit
Bot: Exiting Chatbot. Goodbye!
```