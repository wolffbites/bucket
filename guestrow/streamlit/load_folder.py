from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_folder():
    folder_path = request.form['folderPath']
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
        return jsonify({'status': 'success', 'message': f'Ordner {folder_path} ausgewählt!'})
    else:
        return jsonify({'status': 'error', 'message': 'Ungültiger Ordnerpfad!'})


if __name__ == '__main__':
    app.run(debug=True)


