from flask import Flask, render_template, request
import pickle, numpy as np

app = Flask(__name__)

# Loaded ONCE when the app starts, then kept in memory
similarity = np.load('model/similarity.npy')
titles = pickle.load(open('model/titles.pkl', 'rb'))
popular = pickle.load(open('model/popular.pkl', 'rb'))
meta = pickle.load(open('model/books_meta.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html', books=popular, titles=titles, results=None)

@app.route('/recommend', methods=['POST'])
def recommend():
    name = request.form.get('book')
    if name not in titles:                       # cold start → popular books
        return render_template('index.html', books=popular, titles=titles, results=None,
                               msg="Book not found, showing popular books")
    i = titles.index(name)
    order = np.argsort(similarity[i])[::-1]
    top = [j for j in order if j != i][:5]
    results = [{'title': titles[j], **meta[titles[j]]} for j in top]
    return render_template('index.html', books=popular, titles=titles, results=results, picked=name)

if __name__ == '__main__':
    app.run(debug=True)
    