from flask import Flask,render_template,request
from PIL import Image
from collections import Counter
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'static/assets/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/',methods=['GET','POST'])
def home():
    display = None
    rgb_list =None
    if request.method == 'POST':
        uploaded_file = request.files.get('image')
        if uploaded_file and uploaded_file.filename != '':
            file_path = os.path.join(app.config['UPLOAD_FOLDER'],uploaded_file.filename)
            uploaded_file.save(file_path)
            display = f"/static/assets/uploads/{uploaded_file.filename}"
            im = Image.open(file_path)
            rgb_img = im.convert('RGB')
            colous = list(rgb_img.getdata())
            count_color = Counter(colous)
            top_10 = [color for color , count in count_color.most_common(10)]
            rgb_list = []
            for rgb in top_10:
                r,g,b = rgb
                hex_code = f'#{r:02x}{g:02x}{b:02x}'
                rgb_list.append(hex_code)
            
                
                
            
    return render_template('home.html',img=display,hex_string=rgb_list)


if __name__ == '__main__':
    app.run(debug=True)