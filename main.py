from flask import Flask,render_template,request
from PIL import Image
import numpy as np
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
            img_arry = np.asarray(rgb_img)
            pixel_arry = img_arry.reshape(-1,3)
            print(pixel_arry[0])            
                
                
            
    return render_template('home.html',img=display,hex_string=rgb_list)


if __name__ == '__main__':
    app.run(debug=True)