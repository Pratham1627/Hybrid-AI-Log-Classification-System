---
title: Hybrid AI Log Classification System
emoji: 🚀
colorFrom: red
colorTo: red
sdk: streamlit
app_file: src/streamlit_app.py
tags:
- streamlit
pinned: false
short_description: Hybrid AI Log Classifier using Regex, ML and LLM
license: mit
---

# Log Classification With Hybrid Classification Framework

This project implements a hybrid log classification system, combining three complementary approaches to handle varying levels of complexity in log patterns.

---

## Classification Approaches

1. **Regular Expression (Regex)**: Handles fixed and predictable patterns.

2. **Sentence Transformer + Logistic Regression**: Manages complex patterns when sufficient training data is available.

3. **LLM (Large Language Models)**: Used for complex patterns when labeled training data is not available.

![architecture](src/resources/arch.png)

---

## Setup Instructions

1. **Install Dependencies**:
```bash
   pip install -r requirements.txt
```

2. **Run the FastAPI Server**:
```bash
   uvicorn server:app --reload
```

---

## Usage

Upload a CSV file with `source` and `log_message` columns. The output will have an additional `target_label` column with the classified label for each log.

---

## Disclaimer

**Copyrights Reserved**:  
@Codebasics Inc  
@LearnerX Pvt Ltd  

This project is intended solely for educational purposes.