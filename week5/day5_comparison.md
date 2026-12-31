# Week 5 - Day 5: Local Q&A Bot

## Objective
Build a Local Q&A Bot using ChromaDB and Ollama. The bot retrieves relevant information from a PDF document and generates answers using a local language model.

## Technologies Used
- Python
- ChromaDB
- Ollama
- Llama 3.2:3b
- Qwen 2.5:3b
- PyPDF

## Implementation

1. Loaded the PDF document using PyPDF.
2. Extracted text from the PDF.
3. Split the text into smaller chunks.
4. Stored the chunks in ChromaDB.
5. Retrieved relevant information using semantic search.
6. Generated answers using Ollama.
7. Tested the bot with five questions.
8. Compared Llama 3.2:3b and Qwen 2.5:3b using three questions.

## Model Comparison

Both models were tested using the same three questions:

1. What is machine learning?
2. Explain deep learning in simple words.
3. What is artificial intelligence?

| Criteria | Llama 3.2:3b | Qwen 2.5:3b |
|---|---|---|
| Answer Quality | Good | Very Good |
| Clarity | Good | Very Good |
| Explanation | Detailed | Detailed and structured |
| Accuracy | Good | Good |
| Response Speed | Not measured | Not measured |

### Observations

- Llama 3.2 generated detailed explanations with practical examples.
- Qwen 2.5 provided well-organized answers with clear explanations.
- Both models explained machine learning, deep learning and artificial intelligence effectively.
- Qwen 2.5 provided more structured responses in the tested examples.
- Response speed was not measured.

### Conclusion

Both models successfully generated answers to the three test questions. Qwen 2.5 produced more structured responses, while Llama 3.2 also provided detailed explanations. Based on these tests, Qwen 2.5 performed slightly better in answer presentation.

## Conclusion
The Local Q&A Bot successfully combines ChromaDB semantic search with Ollama to retrieve relevant document information and generate answers. Both language models were tested for comparison.

