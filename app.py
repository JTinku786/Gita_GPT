import os
from flask import Flask, request, render_template, jsonify
from open_ai_heper import get_completion
import json
import pandas as pd

app = Flask(__name__)

@app.route('/')
def index():
    df = pd.read_csv('data/Bhagwad_Gita.csv')
    df['Chapter'] = df['Chapter'].astype(str)
    df = df[df['Chapter'] == "1"]
    return render_template('lessons.html', table=df.to_html(index=False, classes="data-table"))

# Route for the 'lessons' page
@app.route('/lessons')
def lessons():
    selected_chapter = "1"  # Default selection: Arjuna Viṣhāda Yoga (Chapter 1)
    df = pd.read_csv('data/Bhagwad_Gita.csv')
    df['Chapter'] = df['Chapter'].astype(str)
    df = df[df['Chapter'] == str(selected_chapter)]
    df['Audio'] = '<i class="fa fa-volume-up" onclick="playAudio(this)"></i>'
    return render_template('lessons.html', table=df.to_html(index=False, classes="data-table", escape=False), selected_chapter=selected_chapter)

# Route for the 'gpt_answers' page
@app.route('/gpt_answers', methods=['GET'])
def gpt_answers():
    questions_df = pd.read_csv('data/Gita GPT Q&A.csv')
    questions = questions_df['Question'].tolist()
    first_question = questions[0]
    filter_df = questions_df[questions_df['Question'] == first_question]
    filter_df.reset_index(inplace=True, drop=True)
    current_answer = filter_df.loc[0, 'Answer']
    current_answer = pd.read_json(current_answer)
    return render_template('gpt_answers.html', questions=questions, df=current_answer)

# Route for getting GPT answers
@app.route('/get_gpt_answer', methods=['POST'])
def get_gpt_answer():
    gpt_input = request.form['gpt_input']
    questions_df = pd.read_csv('data/Gita GPT Q&A.csv')
    questions = questions_df['Question'].tolist()
    filter_df = questions_df[questions_df['Question'] == gpt_input]
    filter_df.reset_index(inplace=True, drop=True)
    current_answer = filter_df.loc[0, 'Answer']
    current_answer = pd.read_json(current_answer)
    return json.dumps(current_answer.to_dict(orient='records'))

# Route for processing input
@app.route('/process_input', methods=['POST'])
def process_input():
    input_text = request.json['input_text']
    questions_df = pd.read_csv('data/Gita GPT Q&A.csv')
    prompt = f"""
    I want you to only think about Srimad Bhagavad Gita. Generate a list of three bhagavad gita shloka with meaning along \
    with the situation and context 
    Provide them in JSON format with the following keys: 
    shloka, meaning, situation, context.
    """
    response = get_completion(prompt)
    relevant_info = json.loads(response)
    return jsonify({'relevant_info': relevant_info})

@app.route('/filter_by_chapter', methods=['POST'])
def filter_by_chapter():
    chapter = request.form['chapter']
    df = pd.read_csv('data/Bhagwad_Gita.csv')
    if chapter != "":
        df['Chapter'] = df['Chapter'].astype(str)
        df = df[df['Chapter'] == str(chapter)]
        df['Audio'] = '<i class="fa fa-volume-up" onclick="playAudio(this)"></i>'
    return df.to_json(orient='records')

if __name__ == '__main__':
    app.run()
