WhatsApp Hidden Pattern Analyzer (NLP & DL)


This project provides a comprehensive framework to analyze and visualize WhatsApp chat conversations. By transforming raw text data into structured insights, it uncovers hidden patterns, sentiments, and behavioral trends using Natural Language Processing (NLP) and Deep Learning (DL) techniques. 
2. Features
Data Cleaning: Preprocessing WhatsApp .txt files to parse dates, senders, and messages, removing system notifications.
Activity Patterns: Analysis of peak chat times, hourly/daily activity, and message frequency.
NLP Insights:
Sentiment Analysis: VADER or LSTM-based analysis to determine emotional sentiment (Positive, Negative, Neutral).
Keyword & Topic Modeling: Identifying key topics and most frequent words.
Word Cloud Generation: Visual representation of frequent words.
Behavioral Analysis:
User Dynamics: Identifying active members, "ghost" members (passive), and responders.
Emoji/Media Analysis: Tracking top emojis and media sharing trends.
Interactive Visualization: Dashboards created using Streamlit, Matplotlib, and Seaborn. 
JETIR
JETIR
 +10
3. Technology Stack
Languages: Python
NLP/Preprocessing: re, nltk, spacy, emoji
Data Handling: pandas, numpy
Visualization: matplotlib, seaborn, wordcloud, plotly
Deep Learning (Patterns): tensorflow/keras (LSTM for sequence modeling)
App Development: streamlit 
4. Installation
Clone the repository:
bash
git clone https://github.com
cd whatsapp-hidden-pattern-analyzer
Install requirements:
bash
pip install -r requirements.txt
Download NLTK data:
python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
 
5. Usage
Export Chat: Open a WhatsApp chat (Individual/Group) 
 More 
 Export Chat 
 Without Media.
Run the application:
bash
streamlit run app.py
Upload: Upload the exported .txt file into the web interface.
Visualize: Select options to generate insights, word clouds, and sentiment reports. 
GitHub
GitHub
 +4
6. Structure of Project
text
├── data/                  # Sample chat files
├── src/
│   ├── parser.py          # Data extraction and cleaning
│   ├── analyzer.py        # NLP and sentiment analysis functions
│   └── visualize.py       # Matplotlib/Seaborn plotting code
├── app.py                 # Streamlit web app interface
├── requirements.txt
└── README.md
7. Future Scope
Implementing BERT for more accurate contextual sentiment analysis.
Adding Topic Modeling using LDA to find hidden conversation themes.
Real-time chat analysis support. 
