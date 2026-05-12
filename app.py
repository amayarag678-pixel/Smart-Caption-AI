from flask import Flask, render_template, request
from model.caption_model import generate_caption
from werkzeug.utils import secure_filename
from gtts import gTTS
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
AUDIO_FOLDER = 'static/audio'

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def index():

    caption = None
    image_file = None
    audio_file = None

    if request.method == 'POST':

        file = request.files['image']

        if file:

            filename = secure_filename(file.filename)

            image_path = os.path.join(
                app.config['UPLOAD_FOLDER'],
                filename
            )

            file.save(image_path)

            # Generate AI Caption
            caption = generate_caption(image_path)

            # Convert caption to speech
            tts = gTTS(text=caption, lang='en')

            audio_filename = "caption.mp3"

            audio_path = os.path.join(
                AUDIO_FOLDER,
                audio_filename
            )

            tts.save(audio_path)

            image_file = image_path
            audio_file = audio_path

    return render_template(
        'index.html',
        caption=caption,
        image_file=image_file,
        audio_file=audio_file
    )

if __name__ == '__main__':
    app.run(debug=True)