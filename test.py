import os
import numpy as np
import cv2
import tensorflow as tf
from sklearn.metrics import classification_report
import sys

# Reconfigure the standard output encoding to UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# === Parametres ===
model_path = "trained_model3000classes_adni_cnnoff098.keras"
image_input = r'D:\ADNI1_Complete 1Yr 1.5T\ADNI\axial_all_proccess\axial_MCI_378_40.png'  # Peut etre une image ou un dossier
target_size = (224, 224)
class_names = ['AD', 'CN', 'MCI']  # meme ordre que l'entrainement

# === Charger le modele entraine ===
model = tf.keras.models.load_model(model_path)
print("Modele charge.")

# === Afficher le resume du modele ===
model.summary()

# === Fonction de pretraitement ===
def preprocess_image(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    img = cv2.resize(img, target_size)
    img = img.astype('float32') / 255.0
    img = np.expand_dims(img, axis=-1)  # pour (224, 224, 1)
    img = np.expand_dims(img, axis=0)   # pour batch de taille 1
    return img

# === Tester une image unique ===
def test_single_image(image_path):
    img = preprocess_image(image_path)
    prediction = model.predict(img)
    predicted_index = np.argmax(prediction)
    predicted_label = class_names[predicted_index]

    # Convert probabilities to percentages
    probabilities_percent = prediction[0] * 100

    print(f"\nImage: {os.path.basename(image_path)} | Prediction: {predicted_label}")
    print(f"Probabilites: AD: {probabilities_percent[0]:.4f}% | CN: {probabilities_percent[1]:.4f}% | MCI: {probabilities_percent[2]:.4f}%")

# === Tester toutes les images dans un dossier ===
def test_model_on_folder(folder_path):
    y_true = []
    y_pred = []

    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.png'):
            img_path = os.path.join(folder_path, filename)

            img = preprocess_image(img_path)
            prediction = model.predict(img)
            predicted_index = np.argmax(prediction)
            predicted_label = class_names[predicted_index]

            true_label = next((cls for cls in class_names if cls in filename), 'Unknown')
            y_true.append(true_label)
            y_pred.append(predicted_label)

            # Print with UTF-8 encoding to avoid Unicode error
            print(f"{filename.encode('utf-8').decode('utf-8')} | Prediction: {predicted_label} | Reel: {true_label}")

    print("\n=== Rapport de Classification ===")
    print(classification_report(y_true, y_pred, target_names=class_names))

# === Lancer le test ===
if os.path.isfile(image_input):
    test_single_image(image_input)
elif os.path.isdir(image_input):
    test_model_on_folder(image_input)
else:
    print(f"Chemin invalide : {image_input}")
