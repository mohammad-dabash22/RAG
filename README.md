# RAG app

RAG app for Question Answering.

## Requirements

- Python 3.8 or later

#### Install Python 

1) Create a new environment using the following command:
```bash
$ conda create -n mini-rag-app python=3.8
```

2) Activate the environment:
```bash
$ conda activate mini-rag-app
```


### (Optional) Setup you command line interface for better readability

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

## Instalation

### Install the required packages

```bash
$ pip install -r requirements.txt
```

### Setup the environment variables 

```bash
$ cp .env.example .env
```
Set your environment variables in the `.env` file. Like `GROQ_API_KEY` value.

## Run the FastAPI server (you should be in the `src` directory)

```bash
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
```