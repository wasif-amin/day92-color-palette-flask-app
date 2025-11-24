import os
from flask import Flask, request, render_template, redirect, url_for
from color_extractor import find_most_common_colors

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB limit

# Ensure the upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        # Check if the post request has the file part
        if 'file' not in request.files:
            return redirect(request.url) # Reload the page on error

        file = request.files['file']

        # If user does not select file, browser also submits an empty part
        if file.filename == '' or not allowed_file(file.filename):
            return redirect(request.url)

        if file:
            filename = file.filename
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)

            # --- CORE LOGIC CALL ---
            common_colors = find_most_common_colors(file_path, num_colors=8)
            # --- END CORE LOGIC ---

            # Clean up the temporary file (optional but good practice)
            os.remove(file_path)

            # Render the results template
            return render_template('results.html',
                                   colors=common_colors,
                                   original_filename=filename)

    # For GET requests, show the upload form
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
