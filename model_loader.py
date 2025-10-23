from transformers import pipeline
import warnings
warnings.filterwarnings("ignore")
print("Loading model...")
chatbot = pipeline(model="TinyLlama/TinyLlama-1.1B-Chat-v1.0", task="text-generation")
print("Model loaded successfully.")