# Expense Categoriser 

## Overview 

Expense Categoriser is a machine-learning application that categorises expenses into four categories: **Groceries, Transport, Entertainment, and Dining**.

The model analyses transaction descriptions and predicts the most likely category, along with a confidence score. When the model's confidence is below a certain threshold, the transaction is flagged as **Needs Review**, allowing a human to review and correct the prediction. 

## Why I built this 

I built this project after finishing an introudctory Python course and wanted to move beyond small programming exercises into building something more practical. 

I was particulary interested in Artificial Intellegence and wanted to understand how AI systems work. 
Machine Learning seemed like a good place to start, so I chose this project as an opportunity to learn the fundamentals while building a real application. 

One of the biggest lessons I learnt was that machine-learning models can sometimes be wrong. Rather than assuming every prediction is correct, this project uses confidence scores and human review to account for uncertainty and allow the training data to improve over time. 
## Features

- Imports transaction data from Excel files.
- Categorises expenses as **Groceries, Transport, Entertainment or Dining** using a MultiNomial Naive Bayes classifier. 
- Generates confidence scores for each prediction. 
- Flags low-confidence predictions as **Needs Review** for human verification. 
- Allows users to provide corrected categories for reviewed transactions.
- Adds human corrections back into the training data and retrains the model. 
- Exports categorised transactions to a new Excel file. 
- Validates input files and provides user-friendly error messages for invalid data.
- Includes automated tests for core prediction and feedback behaviour. 

## Screenshots 

**Categorising Transactions**

The command-line interface allows users to categorise an Excel file containing transaction descriptions. 
The user selects **Categorise Transactions**, provides the input file, and chooses a name for the generated output file. 

![categorisation demo.png](assets/categorisation%20demo.png)


**Categorised Output**

The application exports the categorised transactions to Excel with the model's predicted category, confidence scores, and review status. 
Predictions below the confidence threshold are marked as **Needs Review**, allowing them to be checked and corrected by a human. 

![categorised outputs.png](assets/categorised%20outputs.png)

**Note:** *This example uses labelled demonstration data, so the existing CATEGORY column is shown alongside PREDICTED_CATEGORY for comparison.*
*The relatively low confidence scores also demonstrate why the application uses human review rather than automatically trusting every prediction.*

**Automated Tests**

The project uses automated tests using **pytest** to verify core predictions and human-feedback behaviour. 

The expected test result is:

![test passing.png](assets/test%20passing.png)


## How it works 
1. **Import Transactions**

    The user provides an Excel file containing transaction descriptions.


2. **Predict Categories**

    Transaction descriptions are converted into TF-IDF features and passed onto a MultiNomial Naive Bayes classifier. 
The model predicts one of four categories: **Groceries, Transport, Entertainment or Dining** 


3. **Measure Confidence** 

    The model also produces a confidence score for each prediction. 


4. **Flag Uncertain Predictions**

    Predictions below the configured confidence threshold are marked as **Needs Review** rather than being automatically trusted. 


5. **Human Review**

    The user can review uncertain transactions and provide a corrected category when necessary. 


6. **Learns From Corrections**

    Human corrections are added to the labeled training data. 
Existing labels for corrected transaction descriptions are replaced, and the model is retrained using the updated dataset. 


7. **Save The Updated Model** 

    The retrained model is saved so that the updated version can be reused the next time the application runs. 


## Human Feedback Loop 

When a predictions is marked as **Needs Review**, the user can manually review the transaction and provide the correct expense category. 

These corrections are added to the labelled training data. If the transaction already exists in the training data with a different category, the old label is replaced by the human correction.

The model is then retrained using the updated training data and saved for future use. This creates a feedback loop where human review can gradually imporve the data avaliable to the model over time. 
## Project Structure 


```text
expense-categoriser/
│
├── categoriser/
│   ├── __init__.py
│   ├── config.py
│   ├── data.py
│   ├── feedback.py
│   ├── model.py
│   └── predictions.py
│
├── data/
│   └── transactions.xlsx
│
├── models/
│   └── categoriser_model.pkl
│
├── tests/
│   ├── test_feedback.py
│   └── test_predictions.py
│
├── .gitignore
└── main.py
```

### Key Files

- **`main.py`** — Entry point for the application and handles the command-line menu and user workflows.
- **`categoriser/config.py`** — Stores application configuration, including file paths and the confidence threshold.
- **`categoriser/data.py`** — Handles loading Excel data.
- **`categoriser/model.py`** — Handles model training, loading, and saving.
- **`categoriser/predictions.py`** — Handles transaction predictions, confidence scores, review statuses, and Excel output.
- **`categoriser/feedback.py`** — Collects human corrections and adds them to the training data.
- **`data/transactions.xlsx`** — Labelled transaction data used to train the model.
- **`models/categoriser_model.pkl`** — Saved trained model.
- **`tests/`** — Automated tests for core feedback and prediction behaviour.
## Installation

### 1. Clone the repository

```bash
git clone https://github.com/bbitty/expense-categoriser.git
cd expense-categoriser
```

### 2. Create a virtual environment

Creating a virtual environment keeps this project's Python packages isolated from other projects on your computer.

```bash
py -m venv .venv
```

### 3. Activate the virtual environment

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 4. Install the dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

The Expense Categoriser menu should now appear in the terminal.
## Usage

Run the application from the project directory:

```bash
python main.py
```

The application will display:

```text
=== EXPENSE CATEGORISER ===
1. Categorise Transactions
2. Process Reviewed Transactions
3. Exit
```

### 1. Categorise Transactions

Your input Excel file must contain a **`DESCRIPTION`** column containing the transaction descriptions to categorise.

1. Select **Option 1 — Categorise Transactions**.
2. Enter the path or filename of the Excel file containing your transactions.
3. Enter the desired name or path for the output Excel file.
4. The application will categorise each transaction and calculate its confidence score.
5. The categorised transactions will be saved to the output Excel file.

The output includes:

- **`PREDICTED_CATEGORY`** — the model's predicted expense category.
- **`CONFIDENCE`** — the model's confidence in its prediction.
- **`STATUS`** — whether the prediction was accepted or requires human review.
- **`CORRECTED_CATEGORY`** — an empty field where a human can enter the correct category when reviewing a transaction.

### 2. Process Reviewed Transactions

After reviewing the output file from Option 1, enter the correct category in **`CORRECTED_CATEGORY`** for any transactions that require correction. Save the reviewed Excel file before continuing.

1. Run the application again.
2. Select **Option 2 — Process Reviewed Transactions**.
3. Enter the path or filename of the reviewed Excel file.
4. The application will extract the human corrections and add them to the labelled training data.
5. If a corrected transaction description already exists in the training data, its old label will be replaced by the human-provided category.
6. The model will be retrained using the updated training data and saved for future use.
7. The application will confirm when the corrections have been processed successfully.
8. Celebrate. 🎉


## Testing

This project includes automated tests using **pytest** to verify core feedback and prediction behaviour.

Developers can run the test suite from the project directory with:

```bash
python -m pytest tests
```
## Model & Approach 

Transaction descriptions are text, while the machine-learning classifier operates on numerical features. 
The application therefore uses **TF-IDF (Term Frequency-Inverse Document Frequency)** to convert the text into numbers. 

TF-IDF assigns numerical weight to terms based on how useful they are for distinguishing one piece of text from others. 
A term receives more weight when it is important within a transaction description but relatively uncommon across the wider training data. 
This transforms descriptions such as "Coles Sydney" into numerical feature vectors that the classifier can process. 

The resulting features are passed onto a **Multinomial Naive Bayes** classifier, which predicts one of four expense categories:

- **Groceries**
- **Transport**
- **Entertainment**
- **Dining**

During development, multiple classification approaches were explored and evaluated before *Multinomial Naive Bayes* was selected for the final application. 

The model also produces class probabilities, which the application uses to calculate a confidence score. Predictions below the configured confidence threshold are flagged as **Needs Review** rather than being automatically accepted. 
## Limitations 

This project was built primarily for learning purposes and is not intended to be a production-ready financial application. 

- **Small training dataset**: The model was trained using a limited number of labelled transactions. Consequently, predictions may be inaccurate or have low confidence, particularly for merchants or descriptions that are not well represented in the training data. 
- **Limited categories**: Transactions can currently only be classified as *Groceries, Transport, Entertainment or Dining*.
- **Required Excel structure**: Input Excel files must contain a **DESCRIPTION** column. 
- **English-language data**: The current model and training data are designed around English transaction descriptions and have not been evaluated into other languages. 
- **Confidence is not certainty**: A high confidence score does not guarantee that a prediction is correct. The confidence threshold is used to support human review rather than eliminate the possibility of incorrect predictions. 
- **Manual file workflow**: Transactions must currently be provided through Excel files. The application does not connect directly to banking services or automatically retrieve new transactions. 
## Future Improvements

Potential improvements for future versions include:

- **Banking integration**: Integrate with supported banking or open-banking services, with explicit user consent, to securely retrieve new transactions rather than requiring manual Excel imports. 
- **Improved user interface**: Replace or supplement the command-line interface with a more user-friendly graphical or web-based interface for importing transactions, reviewing predictions, and correcting categories. 
- **Large and more representive training data**: Expand the labelled dataset to improve the model's ability to generalise to unfamiliar transaction description and merchants. 
- **More categories**: Support a broader range of expense categories beyond *Groceries, Transport, Entertainment, and Dining*.
- **Further model experimentation**: Evaluate additional machine-learning approaches and compare them using appropriate validation metrics before replacing the existing *Multinomial Naive Bayes* classifier.
- **Smarter retraining**: Evaluate newly trained models before replacing the existing saved model, rather than assuming that retraining on additional data automatically improves performance. 

## Developer Workflow

```python
while not model_works:
    cry()
    debug()
    touch_grass()
    try_again()

celebrate()
```