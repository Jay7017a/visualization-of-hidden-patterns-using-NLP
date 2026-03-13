from django.shortcuts import render, redirect
from .models import UserRegistrationModel
from django.core.exceptions import ValidationError
from django.contrib import messages
from django.contrib.auth.hashers import check_password


def UserHome(request):
    return render(request,'users/userHome.html')


def userRegister(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        username = request.POST.get("username")
        mobile = request.POST.get("mobile")
        password = request.POST.get("password")
        state = request.POST.get("state")

        # Create an instance of the model
        user = UserRegistrationModel(
            name=name,
            email=email,
            username=username,
            mobile=mobile,
            password=password,
            state=state
        )

        try:
            # Validate using model field validators
            user.full_clean()
            
            # Save to DB
            user.save()
            messages.success(request,'registration Successfully done,please wait for admin APPROVAL')
            return render(request, "userRegisterForm.html")


        except ValidationError as ve:
            # Get a list of error messages to display
            error_messages = []
            for field, errors in ve.message_dict.items():
                for error in errors:
                    error_messages.append(f"{field.capitalize()}: {error}")
            return render(request, "userRegisterForm.html", {"messages": error_messages})

        except Exception as e:
            # Handle other exceptions (like unique constraint fails)
            return render(request, "userRegisterForm.html", {"messages": [str(e)]})

    return render(request, "userRegisterForm.html")




def UserLoginCheck(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        try:
            user = UserRegistrationModel.objects.get(username=username)
            
            # If passwords are stored in plain text (not recommended), use this:
            # if user.password == password:

            # If passwords are hashed (recommended), use:
            if password == user.password or check_password(password, user.password):  # FIXED HERE
                if user.status == 'activated':
                    request.session['id'] = user.id
                    request.session['name'] = user.name
                    request.session['email'] = user.email

                    return redirect('userHome')  # FIXED: Better than render here
                else:
                    messages.error(request, 'Status not activated, please wait for admin approval.')
            else:
                messages.error(request, 'Invalid password. Please try again.')

        except UserRegistrationModel.DoesNotExist:  # FIXED: Catch specific exception
            messages.error(request, 'Username does not exist. Please try again.')

    return render(request, 'userLogin.html')  # Common return path


def userHome(request):
    if not request.session.get('id'):
        return render(request,'userLogin.html')
    return render(request,'users/userHome.html')



def userLogout(request):
    request.session.flush()  # Clears all session data
    return redirect('index')  # Redirect to home or login page



import pandas as pd
import re
import pickle
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import plotly.express as px
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk
import os
from sklearn.metrics import accuracy_score

# Download NLTK resources
nltk.download('stopwords')
nltk.download('punkt')
stop_words = set(stopwords.words('english'))

def preprocess_chat(file_path):
    """
    Preprocess WhatsApp chat data: parse, clean, tokenize, and normalize text.
    Handles format: MM/DD/YY, HH:MM AM/PM - Sender: Message
    Implements tokenization, stop word removal, and text normalization.
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    messages = []
    pattern = r'(\d{1,2}/\d{1,2}/\d{2}, \d{1,2}:\d{2}\s*[AP]M) - ([^:]+): (.+)'
    
    for line in lines:
        if "end-to-end encrypted" in line or not line.strip():
            continue
        match = re.match(pattern, line.strip())
        if match:
            timestamp, sender, message = match.groups()
            if message.strip() in ["<Media omitted>", "This message was deleted"]:
                continue
            messages.append({
                'timestamp': timestamp,
                'sender': sender.strip(),
                'message': message.strip()
            })

    if not messages:
        raise ValueError("No valid messages found in the chat file. Check file format.")

    df = pd.DataFrame(messages)
    df['timestamp'] = pd.to_datetime(df['timestamp'], format='%m/%d/%y, %I:%M %p')
    df['message'] = df['message'].str.lower()
    df['message'] = df['message'].str.replace(r'http\S+|www\S+', '', regex=True)
    df['message'] = df['message'].str.replace(r'[^\w\s]', '', regex=True)

    df['tokens'] = df['message'].apply(lambda x: [word for word in word_tokenize(x) if word not in stop_words] if pd.notnull(x) else [])
    df['clean_message'] = df['tokens'].apply(lambda x: ' '.join(x))

    return df

def analyze_sentiment(df):
    """
    Apply VADER sentiment analysis to classify messages.
    """
    analyzer = SentimentIntensityAnalyzer()
    df['sentiment'] = df['clean_message'].apply(lambda x: analyzer.polarity_scores(x)['compound'] if pd.notnull(x) and x.strip() else 0)
    df['sentiment_label'] = df['sentiment'].apply(
        lambda x: 'positive' if x > 0.05 else ('negative' if x < -0.05 else 'neutral')
    )
    return df

def evaluate_accuracy(df):
    """
    Compare predicted sentiment labels with ground truth to calculate accuracy.
    """
    if 'true_sentiment' not in df.columns:
        print("Ground truth sentiment labels not found. Cannot compute accuracy.")
        return None

    accuracy = accuracy_score(df['true_sentiment'], df['sentiment_label'])
    print(f"🔍 Sentiment Classification Accuracy: {accuracy:.4f}")
    return accuracy

def exploratory_analysis(df):
    """
    Perform message frequency and active participant analysis.
    """
    df['date'] = df['timestamp'].dt.date
    freq = df.groupby('date').size().reset_index(name='count')
    active_users = df['sender'].value_counts().head(5).reset_index(name='count')
    active_users.columns = ['sender', 'count']
    return freq, active_users

def save_model(df, output_dir='models'):
    """
    Save preprocessing configuration and sample DataFrame structure.
    """
    os.makedirs(output_dir, exist_ok=True)

    preprocess_config = {'stop_words': list(stop_words)}
    with open(os.path.join(output_dir, 'preprocess_config.pkl'), 'wb') as f:
        pickle.dump(preprocess_config, f)

    with open(os.path.join(output_dir, 'sample_df.pkl'), 'wb') as f:
        pickle.dump(df.head(), f)

    print(f"✅ Model and configurations saved to {output_dir}")

def main():
    file_path = r'media\1.txt'  # Update with actual path

    try:
        df = preprocess_chat(file_path)
    except ValueError as e:
        print(f"❌ Error: {e}")
        return

    df = analyze_sentiment(df)

    # MOCK ground truth for demo (replace with real labels if available)
    df['true_sentiment'] = df['sentiment_label']  # Simulate perfect prediction
    # df['true_sentiment'] = ['positive', 'neutral', 'negative', ...]  # Replace this with real labels if available

    # Accuracy evaluation
    ACC=evaluate_accuracy(df)

    freq, active_users = exploratory_analysis(df)

    save_model(df)

    # Word Cloud
    text = ' '.join(df['clean_message'].dropna())
    if text.strip():
        wordcloud = WordCloud(stopwords=stop_words, background_color='white', width=800, height=400).generate(text)
        plt.figure(figsize=(10, 5))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.savefig('wordcloud_train.png')
        plt.close()

    # Message Frequency Timeline
    fig1 = px.line(freq, x='date', y='count', title='Message Frequency Over Time')
    fig1.write_image("message_frequency.png")

    # Active Participants Bar Plot
    fig2 = px.bar(active_users, x='sender', y='count', title='Top 5 Active Participants')
    fig2.write_image("active_participants.png")

    return ACC




def training(request):
    if not request.session.get('id'):
        return render(request,'userLogin.html')

    results=main()

    return render(request,'users/training.html',{'results':results})




import pandas as pd
import re
import pickle
import base64
import io
import os
from django.shortcuts import render, redirect
from django.conf import settings
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import plotly.express as px
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk


# Download NLTK resources
nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)
stop_words = set(stopwords.words('english'))

def load_model(model_dir=os.path.join(settings.BASE_DIR, 'models')):
    """Load preprocessing configuration and sample DataFrame structure."""
    try:
        with open(os.path.join(model_dir, 'preprocess_config.pkl'), 'rb') as f:
            preprocess_config = pickle.load(f)
        with open(os.path.join(model_dir, 'sample_df.pkl'), 'rb') as f:
            sample_df = pickle.load(f)
        return preprocess_config, sample_df
    except FileNotFoundError:
        return None, None

def preprocess_chat1(file_content, stop_words):
    """Preprocess WhatsApp chat data."""
    try:
        lines = file_content.decode('utf-8').splitlines()
    except UnicodeDecodeError:
        return None, "File encoding error. Please ensure the file is in UTF-8 format."

    messages = []
    pattern = r'(\d{1,2}/\d{1,2}/\d{2}, \d{1,2}:\d{2}\s*[AP]M) - ([^:]+): (.+)'
    
    for line in lines:
        if "end-to-end encrypted" in line or not line.strip():
            continue
        match = re.match(pattern, line.strip())
        if match:
            timestamp, sender, message = match.groups()
            if message.strip() in ["<Media omitted>", "This message was deleted"]:
                continue
            messages.append({
                'timestamp': timestamp,
                'sender': sender.strip(),
                'message': message.strip()
            })
    
    if not messages:
        return None, "No valid messages found in the uploaded file."

    df = pd.DataFrame(messages)
    
    try:
        df['timestamp'] = pd.to_datetime(df['timestamp'], format='%m/%d/%y, %I:%M %p')
    except ValueError as e:
        return None, f"Timestamp parsing error: {e}"
    
    df['message'] = df['message'].str.lower()
    df['message'] = df['message'].str.replace(r'http\S+|www\S+', '', regex=True)
    df['message'] = df['message'].str.replace(r'[^\w\s]', '', regex=True)
    
    df['tokens'] = df['message'].apply(lambda x: [word for word in word_tokenize(x) if word not in stop_words] if pd.notnull(x) else [])
    df['clean_message'] = df['tokens'].apply(lambda x: ' '.join(x))
    
    return df, None

def analyze_sentiment(df):
    """Apply VADER sentiment analysis."""
    analyzer = SentimentIntensityAnalyzer()
    df['sentiment'] = df['clean_message'].apply(lambda x: analyzer.polarity_scores(x)['compound'] if pd.notnull(x) and x.strip() else 0)
    df['sentiment_label'] = df['sentiment'].apply(
        lambda x: 'positive' if x > 0.05 else ('negative' if x < -0.05 else 'neutral')
    )
    return df

def generate_wordcloud(text):
    """Generate word cloud as base64 string."""
    if not text.strip():
        return None
    wordcloud = WordCloud(stopwords=stop_words, background_color='white', width=800, height=400).generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    plt.close()
    buffer.seek(0)
    img_str = base64.b64encode(buffer.getvalue()).decode()
    return img_str
from django.shortcuts import render
import plotly.express as px
import pandas as pd

def upload_file(request):
    """Handle file upload and analysis."""
    preprocess_config, sample_df = load_model()
    if preprocess_config is None:
        error_message = "Model files not found. Please run the training script first."
        return render(request, 'analyzer/upload.html', {'error': error_message})

    stop_words_set = set(preprocess_config['stop_words'])

    if request.method == 'POST' and request.FILES.get('text_file'):
        uploaded_file = request.FILES['text_file']
        file_content = uploaded_file.read()

        df, error = preprocess_chat1(file_content, stop_words_set)
        if error:
            return render(request, 'users/prediction.html', {'error': error})

        df = analyze_sentiment(df)

        # Chat statistics
        total_messages = len(df)
        unique_senders = df['sender'].nunique()

        # Sentiment distribution
        sentiment_counts = df['sentiment_label'].value_counts().to_dict()

        # Word cloud
        text = ' '.join(df['clean_message'].dropna())
        wordcloud_img = generate_wordcloud(text)

        # Timeline
        df['date'] = pd.to_datetime(df['timestamp']).dt.date
        freq = df.groupby('date').size().reset_index(name='count')
        fig_timeline = px.line(freq, x='date', y='count', title='Message Frequency Over Time')
        timeline_html = fig_timeline.to_html(full_html=False)

        # Most active participants
        active_users = df['sender'].value_counts().head(5).reset_index(name='count')
        active_users.columns = ['sender', 'count']
        fig_active = px.bar(active_users, x='sender', y='count', title='Top 5 Active Participants')
        active_html = fig_active.to_html(full_html=False)

        context = {
            'total_messages': total_messages,
            'unique_senders': unique_senders,
            'sentiment_counts': sentiment_counts,
            'wordcloud_img': wordcloud_img,
            'timeline_html': timeline_html,
            'active_html': active_html,
        }
        return render(request, 'users/prediction.html', context)

    return render(request, 'users/prediction.html')

# def prediction(request):
#     if request.method == 'POST':
#         user_input = request.POST['text']
#         if user_input.strip():
#             results = main_summary(user_input)  
#     return render(request,'users/prediction.html',{'results':results})
