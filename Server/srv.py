"""Local research prototype. For software tests use create_app with a stub."""
from pathlib import Path
from threading import Lock
from uuid import uuid4

from flask import Flask, request


def predict_image(filename):
    # The original module loads CUDA models and dataset metadata at import.
    from single_image_inference import single_img_infer

    return single_img_infer(filename)


def create_app(predict=predict_image, upload=None):
    app = Flask(__name__)
    app.config['MAX_CONTENT_LENGTH'] = 8 * 1024 * 1024
    # The archived inference code uses a shared CSV in the working directory.
    prediction_lock = Lock()

    @app.route('/', methods=['GET', 'POST'])
    def handle_request():
        return 'Successful Connection'

    @app.route('/login', methods=['GET', 'POST'])
    def handle_login():
        # Compatibility endpoint for the coursework client. No authentication.
        return 'Login'

    @app.post('/x')
    def handle_image_request():
        image = request.files.get('image')
        if image is None or not image.filename:
            return 'Please supply an image', 400
        suffix = Path(image.filename).suffix.lower()
        if suffix not in {'.jpg', '.jpeg', '.png'}:
            return 'Expected JPEG or PNG', 415
        # The original explainer prepends a prefix to a relative basename.
        name = uuid4().hex + suffix
        explanation = None
        try:
            image.save(name)
            with prediction_lock:
                score, explanation = predict(name)
                if upload is not None:
                    upload(explanation)
            return str(round(float(score) * 100, 3)) + ' %'
        finally:
            Path(name).unlink(missing_ok=True)
            if explanation and Path(explanation).name == 'lime_' + name:
                Path('lime_' + name).unlink(missing_ok=True)

    return app


app = create_app()

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
