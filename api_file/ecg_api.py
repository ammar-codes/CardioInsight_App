# from flask import Flask, request, jsonify
# import os
# from werkzeug.utils import secure_filename
# from ECG import ECG  # Assuming your ECG class is in a file named ECG.py

# # Initialize Flask app
# app = Flask(__name__)

# # Folder to save uploaded images
# UPLOAD_FOLDER = './uploads'
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# # Allowed file extensions
# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

# def allowed_file(filename):
#     """Check if the uploaded file has an allowed extension."""
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# # Initialize the ECG class
# ecg_analyzer = ECG()

# @app.route('/predict', methods=['POST'])
# def predict_ecg():
#     if 'image' not in request.files:
#         return jsonify({'error': 'No image uploaded'}), 400

#     file = request.files['image']
#     if file.filename == '':
#         return jsonify({'error': 'No selected file'}), 400

#     if file and allowed_file(file.filename):
#         # Save the uploaded image
#         filename = secure_filename(file.filename)
#         filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#         file.save(filepath)

#         try:
#             # Run the ECG analysis
#             image = ecg_analyzer.getImage()  # Replace with loading the saved file
#             grayscale_image = ecg_analyzer.GrayImage(image)
#             leads = ecg_analyzer.DividingLeads(grayscale_image)
#             ecg_analyzer.PreprocessingLeads(leads)
#             ecg_analyzer.SignalExtraction_Scaling(leads)
#             test_final = ecg_analyzer.CombineConvert1Dsignal()
#             reduced_result = ecg_analyzer.DimensionalReduciton(test_final)
#             prediction = ecg_analyzer.ModelLoad_predict(reduced_result)

#             return jsonify({'prediction': prediction}), 200

#         except Exception as e:
#             return jsonify({'error': str(e)}), 500

#     else:
#         return jsonify({'error': 'Invalid file type. Only PNG, JPG, and JPEG are allowed.'}), 400

# if __name__ == '__main__':
#     app.run(debug=True, host='0.0.0.0', port=5000)
# # from flask import Flask, request, jsonify

# # app = Flask(__name__)

# # @app.route('/predict', methods=['POST'])
# # def predict():
# #     if 'image' not in request.files:
# #         return jsonify({"error": "No image uploaded"}), 400

# #     file = request.files['image']
# #     # Save the file temporarily if needed
# #     file_path = f"temp/{file.filename}"
# #     file.save(file_path)

# #     # Load and process the image
# #     ecg_analyzer = ECG()
# #     image = ecg_analyzer.getImage(file_path)
# #     grayscale_image = ecg_analyzer.GrayImage(image)
# #     Leads = ecg_analyzer.DividingLeads(grayscale_image)
# #     ecg_analyzer.PreprocessingLeads(Leads)
# #     test_final = ecg_analyzer.CombineConvert1Dsignal()
# #     reduced_result = ecg_analyzer.DimensionalReduciton(test_final)
# #     prediction = ecg_analyzer.ModelLoad_predict(reduced_result)

# #     # Return the prediction
# #     return jsonify({"prediction": prediction})

# # if __name__ == '__main__':
# #       app.run(debug=True, host='0.0.0.0', port=5000)
from flask import Flask, request, jsonify
import os
from werkzeug.utils import secure_filename
from ECG import ECG  # Assuming your ECG class is in a file named ECG.py

# Initialize Flask app
app = Flask(__name__)

# Folder to save uploaded images
UPLOAD_FOLDER = './uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    """Check if the uploaded file has an allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Initialize the ECG class
ecg_analyzer = ECG()

@app.route('/predict', methods=['POST'])
def predict_ecg():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file and allowed_file(file.filename):
        # Save the uploaded image
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        try:
            # Ensure the image is passed correctly to the ECG analyzer
            print(f"Processing image: {filepath}")

            # Pass the file path to getImage method
            image = ecg_analyzer.getImage(filepath)  # Load the image using its file path
            
            grayscale_image = ecg_analyzer.GrayImage(image)  # Process the image
            print(f"Grayscale image: {grayscale_image}")
            
            leads = ecg_analyzer.DividingLeads(grayscale_image)
            print(f"Leads detected: {leads}")
            
            ecg_analyzer.PreprocessingLeads(leads)
            ecg_analyzer.SignalExtraction_Scaling(leads)
            test_final = ecg_analyzer.CombineConvert1Dsignal()
            reduced_result = ecg_analyzer.DimensionalReduciton(test_final)
            
            # Get prediction using the processed image data
            prediction = ecg_analyzer.ModelLoad_predict(reduced_result)

            # Return the prediction as JSON
            return jsonify({'prediction': prediction}), 200

        except Exception as e:
            return jsonify({'error': str(e)}), 500

    else:
        return jsonify({'error': 'Invalid file type. Only PNG, JPG, and JPEG are allowed.'}), 400

if __name__ == '__main__':
    app.run(debug=True, host='192.168.10.11', port=5000)
