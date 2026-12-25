# Melanoma image classification · Android research prototype

How does the choice of network and input image size affect a skin lesion classification experiment? This coursework includes a Greek report, the original CNN training and evaluation scripts, and a Flask adapter for the mobile workflow.

[Read the report in Greek](./Stavros_Ketseas_report.pdf) · [Route tests](./Server/test_routes.py) · [Training code](./CNN/train.py) · [Portfolio](https://stavrosketseas.com/#works)

## Try the server contract offline

Use Python 3.10+ and a fresh virtual environment. From the repository root:

```sh
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# In Windows PowerShell use .venv\Scripts\Activate.ps1 instead
python -m pip install "Flask>=3.1,<4"
python -m unittest discover -s Server -p "test_routes.py" -v
```

The four tests use Flask’s in-process client and a stub that returns a fixed value. They exercise the connection, missing file, unsupported extension, unique upload names and cleanup. They need no GPU, model, patient photo, remote account or credentials. The example response tests formatting only.

## System boundary

| Part | What you can inspect |
| --- | --- |
| [Report](./Stavros_Ketseas_report.pdf) | Architecture, methodology, results from p. 25, limitations and further work from p. 30 |
| [CNN](./CNN) | Data processing, model definitions, training, prediction and evaluation |
| [Server](./Server/srv.py) | Local Flask interface. `POST /x` expects multipart field `image`. The login route is a historical placeholder. |
| [Single-image code](./Server/single_image_inference.py) | Checkpoint loading and the LIME explanation routine |
| Android client | Described in the report. Source and APK are absent from this archive. |

## Requirements for the historical experiment

The [archived requirements](CNN/requirements.txt) include an old CUDA-specific PyTorch build. Keep that environment separate from the Flask tests. See [the original competition solution](https://github.com/haqishen/SIIM-ISIC-Melanoma-Classification-1st-Place-Solution) for the training procedure and data layout and [the referenced weights](https://www.kaggle.com/boliu0/melanoma-winning-models) for the pretrained ensemble. The original authors retain credit for the competition code.

The single-image script reads paths relative to `Server/`. It expects training and test metadata under `jpeg-melanoma-768x768/`, additional training metadata under `jpeg-isic2019-768x768/`, and five checkpoints in `melanoma-winning-models/` named `9c_b7ns_1e_640_ext_15ep_best_fold0.pth` through `9c_b7ns_1e_640_ext_15ep_best_fold4.pth`. The model assets, datasets and CUDA environment are external. The mobile UI and real predictions were not reproduced by the route tests.

### Scope and data handling

This is academic software for studying an image pipeline. It has no clinical validation. Use fictional test data only. The server defaults to loopback with Flask debugging off. The legacy model is loaded lazily, writes an intermediate CSV and requires its original environment. The original [storage adapter](./Server/firebase_python.py) is optional and disabled by default. Keep any local configuration out of Git.

## Ελληνικά

Στην αναφορά παρουσιάζονται η αρχιτεκτονική της εφαρμογής και τα πειράματα ταξινόμησης. Οι δοκιμές εκτελούν τη ροή του αιτήματος με τεχνητά δεδομένα, χωρίς μεταφόρτωση σε εξωτερική υπηρεσία ή χρήση του εκπαιδευμένου μοντέλου.
