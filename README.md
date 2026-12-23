# GIMANEE

A health chatbot with short health guides, in English and Thai. The language model was trained from scratch and runs on your own computer.

![The GIMANEE home page in English, with a question and reply in the chat](docs/images/home-en.jpg)

> [!WARNING]
> GIMANEE is a student project, not a medical service. The chatbot was trained on a small dataset, so its replies can be wrong or miss the question, and it mostly covers common symptoms. In an emergency in Thailand, call **1669**.

## Features

- **Chatbot:** takes questions in English or Thai and replies in the language of the page. Messages that mention certain danger signs get a number to call instead of a reply.
- **Health guides:** influenza, COVID-19, headache, stomach ache, sleep and exercise, each with a link to its source (WHO, NHS or CDC).
- **BMI calculator:** uses the Asia-Pacific cut-offs for adults.
- **Two languages:** English by default, with a switch to Thai. Switching also changes the replies already in the chat.

| Health guides | Thai version |
| --- | --- |
| ![The headache guide, listing causes, what helps and when to get help](docs/images/guide-en.jpg) | ![The home page in Thai](docs/images/home-th.jpg) |

## Getting started

You need [Python 3.10](https://www.python.org/downloads/) and Git. A GPU is not required.

```powershell
git clone https://github.com/PansEz/gimanee.git
cd gimanee
py -3.10 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m backend
```

Then open <http://127.0.0.1:5000>. The trained model (46 MB) and the English-Thai translator (84 MB) are included in the repository.

On macOS or Linux, create the environment with `python3.10 -m venv .venv` and use `.venv/bin/python` in the other commands. The project has only been tested on Windows.

If port 5000 is taken, add `--port 8000`. Once installed, everything works offline except the web font, which falls back to a system font.

## Project structure

```text
backend/     Flask server, model, translation and safety checks
frontend/    The website: plain HTML, CSS and JavaScript, no build step
  js/locales/  All page text, one file per language
models/      Trained model, tokenizer and translator
data/        Training and validation pairs, stored as token ids
training/    Scripts to build the tokenizer, prepare data, train and export
tests/       Automated tests
```

Run the tests with:

```powershell
.venv\Scripts\python -m unittest
```

### API

`POST /api/chat` takes `{"message": "ปวดหัว"}` and returns:

```json
{ "reply": { "th": "...", "en": "..." } }
```

A message that matches a danger sign returns only `{"notice": "emergency"}` or `{"notice": "crisis"}`. If there is no reply, the response has an `error` code. `GET /api/status` reports whether the models are loaded.

## How a reply is made

1. An English question is translated to Thai with an [OPUS-MT](https://github.com/Helsinki-NLP/Opus-MT) model that runs offline.
2. GIMANEE writes 16 possible answers in Thai, or 32 if none of the first 16 is on topic.
3. Each answer is compared with [backend/phrases.py](backend/phrases.py), a list of sentences from the training data with prepared English translations. Answers with unknown text, or with sentences on an unrelated topic, are dropped.
4. The best remaining answer is shown. If none is left, the chatbot says it has no good answer.

Replies are not machine translated, because the translators tested for this project changed the meaning of medical advice.

## The model

| | |
| --- | --- |
| Architecture | GPT, based on nanoGPT: 6 layers, 6 heads, 384 dimensions |
| Size | 11.5 million parameters |
| Tokenizer | SentencePiece unigram, 1,200 tokens |
| Training data | 32,387 question-and-answer pairs, plus 3,599 for validation |
| Validation loss | 0.323 after 2,000 steps |

The pairs were collected from Thai health sources, including MorProm (หมอพร้อม), Pantip and Hugging Face datasets.

### Limitations

- **The validation loss looks better than the model is.** The answers repeat a lot: the training set has only 4,315 different ones, and 93% of validation answers also appear in it. The score mostly measures recall, not how the model handles new questions.
- **Replies may not match the question.** The training data is small and repetitive, so replies are often generic or about a different symptom.
- **The scope is narrow.** The chatbot mostly gives basic advice about common symptoms. It is not suited to detailed questions about diseases, medicines or treatment.
- Only prepared sentences are shown, so the chatbot has little to say on topics outside that list.
- The English-to-Thai translation of a question can be wrong.
- Each message is answered on its own, with no memory of the conversation.
- Danger signs are found by matching keywords, so many phrasings are missed.

### Training it again

```powershell
.venv\Scripts\python -m training.prepare_data
.venv\Scripts\python -m training.train
.venv\Scripts\python -m training.export_model
```

This prepares the data, trains `models/ckpt.pt` and exports it to `models/gimanee.pt`, which the website loads. **The last two steps overwrite those files.** Training needs an NVIDIA GPU to be practical, along with a [CUDA build of PyTorch](https://pytorch.org/get-started/previous-versions/). The defaults are the settings saved in the original checkpoint, but this shortened script has only been tested on short runs, so results may differ.

The full original checkpoint is available from [release 1.1](https://github.com/PansEz/gimanee/releases/tag/1.1).

## Credits

Made by **Soroj Sungkhanun** as a first project in 2025.

The model and training code are adapted from [nanoGPT](https://github.com/karpathy/nanoGPT) by Andrej Karpathy, under the [MIT License](training/LICENSE-nanoGPT).

English questions are translated with OPUS-MT by Jörg Tiedemann and Santhosh Thottingal, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and packaged by [Argos Translate](https://github.com/argosopentech/argos-translate). See [its notes](models/translator/README.md).
