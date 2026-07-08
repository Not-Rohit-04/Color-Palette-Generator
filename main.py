from flask import Flask,render_template,request
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'static/assets/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/',methods=['GET','POST'])
def home():
    display = None
    if request.method == 'POST':
        uploaded_file = request.files.get('image')
        if uploaded_file and uploaded_file.filename != '':
            file_path = os.path.join(app.config['UPLOAD_FOLDER'],uploaded_file.filename)
            uploaded_file.save(file_path)
            display = f"/static/assets/uploads/{uploaded_file.filename}"
    return render_template('home.html',img=display)


if __name__ == '__main__':
    app.run(debug=True)