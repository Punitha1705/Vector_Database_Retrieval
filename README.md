# Vector Database Retrieval Testing using ChromaDB

## Project Overview

This project demonstrates how to store documents in a vector database and retrieve relevant information based on user queries using ChromaDB.

It also uses Pytest to test the retrieval functionality and verify whether the retrieved results are correct, relevant, and not empty.

## Technologies Used

- Python
- ChromaDB
- Pytest

## Project Structure

```text
Vector_Database_Retrieval/
│
├── app.py
├── test_app.py
├── requirements.txt
└── README.md
```

## Features

- Create a ChromaDB collection.
- Store Python-related sample documents.
- Retrieve relevant document chunks based on user queries.
- Validate user search queries.
- Test retrieval functionality using Pytest.
- Verify retrieved results are not empty.
- Check content relevance and data types.
- Test invalid input handling.
- Identify intentional test failures.

## Installation

**Step 1: Clone the repository**

```bash
git clone https://github.com/Punitha1705/Vector_Database_Retrieval.git
```

**Step 2: Navigate to the project directory**

```bash
cd Vector_Database_Retrieval
```

**Step 3: Install dependencies**

```bash
pip install -r requirements.txt
```

## Requirements

```text
chromadb
pytest
```

## How to Run the Project

**Step 1: Run the application**

```bash
python app.py
```

**Step 2: Run all test cases**

```bash
pytest -v
```

**Step 3: Run a specific test case**

```bash
pytest test_app.py::test_retrieval_not_empty -v
```

## Test Cases

| Test Case | Description |
|---|---|
| TC01 | Verify retrieved results are not empty. |
| TC02 | Verify retrieved content is relevant. |
| TC03 | Check whether the output is a list. |
| TC04 | Verify the maximum retrieval count. |
| TC05 | Test Python-related queries. |
| TC06 | Check whether retrieved chunks are strings. |
| TC07 | Verify chunks are not empty strings. |
| TC08 | Check repeated query retrieval. |
| TC09 | Verify retrieved content length. |
| TC10 | Test invalid query handling. |
| TC11 | Intentionally failed test for incorrect result count. |


## Expected Output

The project includes 10 positive test cases and 2 intentionally failed test cases.

```text
10 passed, 1 failed
```

The two failed test cases demonstrate how Pytest identifies incorrect expected results.

## Concepts Covered

- Vector Database
- ChromaDB Collections
- Document Embeddings
- Text Retrieval
- Similarity Search
- Pytest
- Positive and Negative Testing
- Assertion Validation

## Learning Outcome

Through this project, I learned how to create a vector database, store documents, retrieve relevant information using similarity search, and validate retrieval functionality using automated test cases.

GitHub: [Punitha1705](https://github.com/Punitha1705)
