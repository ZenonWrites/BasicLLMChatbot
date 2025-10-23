from model_loader import chatbot
from chat_memory import ChatMemory

memory = ChatMemory(limit=10)

print("Chatbot is ready, for exit type /exit")
print("="*40)

while True:
  user_input = input()
  if user_input == "/exit":
     print("Exiting chatbot. Goodbye!")
     break

  #user memory adding to the model
  memory.add_message({"role": "user", "content": user_input})

  #Get full history list from memory
  conversation_history_list = memory.get_history_list()

  #Call the model
  bot_output = chatbot(
    conversation_history_list,
    max_new_tokens=200,
    pad_token_id=chatbot.tokenizer.eos_token_id
   )

  bot_response_dict = bot_output[0]['generated_text'][-1]

  memory.add_message(bot_response_dict)

  print(f"Bot: {bot_response_dict['content']}")
  print("="*40)