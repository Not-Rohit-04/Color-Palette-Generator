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
    hex_codes =None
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
            unique_colors,counts = np.unique(pixel_arry,return_counts=True,axis=0)
            top_10_count_indices = np.argsort(counts)[::-1][:10]
            top_10_colors = unique_colors[top_10_count_indices]
            hex_codes = [f'#{r:02x}{g:02x}{b:02x}' for r,g,b in top_10_colors]
                        
                
                
            
    return render_template('home.html',img=display,hex_string=hex_codes)


if __name__ == '__main__':
    app.run(debug=True)