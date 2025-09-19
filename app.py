
import os, uuid, json
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.utils import secure_filename
import PyPDF2, nltk, random, re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
STOP = set(stopwords.words('english'))

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = 'secret123'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Firebase placeholder
FIREBASE_CONFIG = {
    'apiKey': 'YOUR_FIREBASE_API_KEY',
    'authDomain': 'YOUR_PROJECT.firebaseapp.com',
    'databaseURL': 'YOUR_DATABASE_URL',
    'projectId': 'YOUR_PROJECT_ID'
}

users_file = 'users.json'

def save_user_data(username, data):
    try:
        with open(users_file,'r') as f: users = json.load(f)
    except: users={}
    users[username] = data
    with open(users_file,'w') as f: json.dump(users,f)

def load_user_data(username):
    try:
        with open(users_file,'r') as f: users = json.load(f)
        return users.get(username,{})
    except: return {}

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('home'))
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    session['username'] = username
    return redirect(url_for('home'))

@app.route('/home')
def home():
    if 'username' not in session: return redirect('/')
    return render_template('home.html', username=session['username'])

@app.route('/progress')
def progress():
    if 'username' not in session: return redirect('/')
    data = load_user_data(session['username'])
    return render_template('progress.html', data=data)

if __name__=='__main__':
    app.run(debug=True)
