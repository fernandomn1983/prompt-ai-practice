# My PROMPT Evaluation #

## Goal ##

The goal of this project is to evaluate the performance of a prompt using the GROQ API. The evaluation will be based on a set of predefined metrics and criteria, which will be used to assess the quality and effectiveness of the prompt.

## Setting up your environment ##
It is necessary to run some commands in your preferred CLI (i.e. GitBash):

- Preparing a virtual environment:

``
python -m venv .venv
``

- Activating your virtual environment (one of these):

```
source .venv/bin/activate
source .venv/Scripts/activate
```

- Installing and upgrading PIP:

``
python -m pip install --upgrade pip
``

- Installing needed packages:

``
pip install -r requirements.txt
``

- Verifying installed packages:

``
pip list
``

- It is necessary to setup a .env with this variable:

```
GROQ_API_KEY=my-secure-apy-key-from-groq
```

- Finally, you can run the evaluation script with the following command:

```
python main.py
```

## How to use the evaluation script ##
RefCoBot - Refactorer Code Bot

This tool refactor a source code you provide it. 

For that end:

1. You must put your file in /examples/before folder.
2. Provide its name.
3. Provide the programming language.
4. Wait for the tool to finish. 
5. The result of refactoring will be stored in /examples/after folder.