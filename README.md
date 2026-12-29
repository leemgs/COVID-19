<p align="center">
  <img src="assets/repo-logo.svg" alt="COVID-19 logo" width="100%">
</p>

# COVID-19 Detection from Chest X-Rays (PA)

> #### The Model File Uploaded in the Repository is a preliminary model and is under investigational and research use. Further the model is incrementally trained everyday with the new data images that are being uploaded by the sources.


### Dataset

+ #### COVID -19 Data [Source](https://www.sirm.org/category/senza-categoria/covid-19/)
+ #### Healthy & Pneumonia [Source](https://www.kaggle.com/paultimothymooney/chest-xray-pneumonia)

![Sample chest X-ray images](Reference_Materials/Sample_image.png)

### AI Algorithm
The X-ray data used for the development of the AI system has been acquired from primarily two public databases namely, SIRM - Società Italiana di Radiologia Medica e Interventistica and Kaggle. Predominantly the data was acquired from three different categories i.e. Normal/ Healthy People, Pneumonia and Covid-19. The X-ray data considered in the study were from posteroanterior view where the X-ray beam enters through the posterior (back) aspect of the chest and exits out of the anterior (front) aspect, where the beam is detected. For detecting Covid-19 and classifying the data into Normal, Pneumonia and COVID-19, an AI engine leveraging Convolutional Neural Network was developed. The CNN algorithm developed performed pretty well by plotting an overall accuracy of 98.141%. Further, it was derived from the outcomes that the recall for the COVID-19 X-Rays was 100% with an AUC – ROC of 0.99.

![ROC curve](Reference_Materials/ROC.png)

### Repository structure

The images above previously linked to the upstream repository <https://github.com/TerenzAI/COVID-19>; they are now served from `Reference_Materials/` in this repository.

```
main.py                    # CLI: classify one chest X-ray image
Models/Model.py            # GenerateModel: rebuilds the CNN from JSON and loads the weights
Models/Model-18-3.json     # Keras Sequential architecture (input 256x256x3, 3-way softmax)
Models/Model-18-3.h5       # Trained weights (preliminary model)
Utils/utilities.py         # get_data (resize to 256x256, scale to [0,1]) and print_result
Demo.jpeg                  # Sample input image
Reference_Materials/       # Sample images and ROC curve shown above
```

### Requirements

+ Python 3 (the project was developed with Python 3.7)
+ TensorFlow 2.x (`tf.keras`; the saved architecture was written by Keras 2.2.4-tf) and NumPy
+ Pillow (used by `tf.keras.preprocessing.image.load_img`)

### Usage

```bash
python main.py Demo.jpeg
```

The image is resized to 256x256 RGB and classified into one of three classes; the script
prints the predicted class and its confidence:

| Class index | Output |
|---|---|
| 0 | Pneumonia |
| 1 | Healthy |
| 2 | COVID-19 suspect |

CLI help and input-path validation can be tested without TensorFlow, the model weights, or any image files:

```bash
python -m unittest discover -s tests
```

The tests cover argument handling only, not model inference or performance.

> This is a research prototype, not a medical device; it must not be used for diagnosis.
