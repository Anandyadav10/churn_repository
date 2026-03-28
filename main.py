import os
import sys
import pandas as pd
import numpy as np
from flask import Flask, render_template, request, jsonify
import joblib
import warnings
warnings.filterwarnings('ignore')

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import local modules
try:
    from train_model import train_and_save_model
    print("✅ Successfully imported train_model module")
except ImportError as e:
    print(f"⚠️ Could not import train_model: {e}")
    train_and_save_model = None

class CustomerChurnPredictor:
    def __init__(self):
        self.app = Flask(__name__)
        self.model = None
        self.model_path = 'model.pkl'
        self.data_path = 'WA_Fn-UseC_-Telco-Customer-Churn.csv.xls'
        self.setup_routes()
        self.load_or_train_model()
    
    def load_or_train_model(self):
        """Load existing model or train a new one"""
        try:
            if os.path.exists(self.model_path):
                self.model = joblib.load(self.model_path)
                print("✅ Model loaded successfully")
            else:
                print("🔄 Training new model...")
                if train_and_save_model:
                    train_and_save_model()
                    self.model = joblib.load(self.model_path)
                else:
                    self.train_basic_model()
        except Exception as e:
            print(f"⚠️ Error loading model: {e}")
            self.train_basic_model()
    
    def train_basic_model(self):
        """Train a basic model if no training data is available"""
        try:
            # Sample data for basic model
            sample_data = {
                'customerID': range(100),
                'gender': np.random.choice(['Male', 'Female'], 100),
                'SeniorCitizen': np.random.choice([0, 1], 100),
                'Partner': np.random.choice(['Yes', 'No'], 100),
                'Dependents': np.random.choice(['Yes', 'No'], 100),
                'tenure': np.random.randint(1, 72, 100),
                'PhoneService': np.random.choice(['Yes', 'No'], 100),
                'MultipleLines': np.random.choice(['Yes', 'No', 'No phone service'], 100),
                'InternetService': np.random.choice(['DSL', 'Fiber optic', 'No'], 100),
                'OnlineSecurity': np.random.choice(['Yes', 'No', 'No internet service'], 100),
                'OnlineBackup': np.random.choice(['Yes', 'No', 'No internet service'], 100),
                'DeviceProtection': np.random.choice(['Yes', 'No', 'No internet service'], 100),
                'TechSupport': np.random.choice(['Yes', 'No', 'No internet service'], 100),
                'StreamingTV': np.random.choice(['Yes', 'No', 'No internet service'], 100),
                'StreamingMovies': np.random.choice(['Yes', 'No', 'No internet service'], 100),
                'Contract': np.random.choice(['Month-to-month', 'One year', 'Two year'], 100),
                'PaperlessBilling': np.random.choice(['Yes', 'No'], 100),
                'PaymentMethod': np.random.choice(['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'], 100),
                'MonthlyCharges': np.random.uniform(18, 118, 100),
                'TotalCharges': np.random.uniform(18, 8000, 100),
                'Churn': np.random.choice(['Yes', 'No'], 100)
            }
            
            df = pd.DataFrame(sample_data)
            self.model = self.create_model_from_data(df)
            joblib.dump(self.model, self.model_path)
            print("✅ Basic model trained and saved")
        except Exception as e:
            print(f"❌ Error training basic model: {e}")
            raise
    
    def create_model_from_data(self, df):
        """Create a machine learning model from data"""
        from sklearn.preprocessing import LabelEncoder
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.model_selection import train_test_split
        
        # Preprocess data
        df_processed = df.copy()
        
        # Encode categorical variables
        le_dict = {}
        for column in df_processed.select_dtypes(include=['object']).columns:
            if column != 'Churn':
                le = LabelEncoder()
                df_processed[column] = le.fit_transform(df_processed[column])
                le_dict[column] = le
        
        # Handle missing values
        df_processed = df_processed.replace(' ', np.nan)
        df_processed = df_processed.fillna(df_processed.mean())
        
        # Prepare features and target
        X = df_processed.drop(['customerID', 'Churn'], axis=1)
        y = LabelEncoder().fit_transform(df_processed['Churn'])
        
        # Split and train
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        
        # Store preprocessing info
        preprocessing_info = {
            'feature_names': X.columns.tolist(),
            'label_encoders': le_dict,
            'model_type': 'RandomForestClassifier'
        }
        
        joblib.dump(preprocessing_info, 'preprocessing_info.pkl')
        
        return model
    
    def preprocess_input(self, input_data):
        """Preprocess input data for prediction"""
        try:
            # Load preprocessing info
            preprocessing_info = joblib.load('preprocessing_info.pkl')
            feature_names = preprocessing_info['feature_names']
            label_encoders = preprocessing_info['label_encoders']
            
            # Create DataFrame from input
            df_input = pd.DataFrame([input_data])
            
            # Encode categorical variables
            for column, le in label_encoders.items():
                if column in df_input.columns:
                    try:
                        df_input[column] = le.transform(df_input[column])
                    except ValueError:
                        # Handle unknown categories
                        df_input[column] = 0
            
            # Ensure all required features are present
            for feature in feature_names:
                if feature not in df_input.columns:
                    df_input[feature] = 0
            
            # Select only required features in correct order
            df_input = df_input[feature_names]
            
            return df_input.values
        except Exception as e:
            print(f"⚠️ Error in preprocessing: {e}")
            # Fallback: return basic numeric array
            return np.array([[0] * len(feature_names)])
    
    def predict_churn(self, customer_data):
        """Predict churn probability for a customer"""
        try:
            if not self.model:
                return {'error': 'Model not loaded'}, 500
            
            # Preprocess input
            processed_data = self.preprocess_input(customer_data)
            
            # Make prediction
            prediction = self.model.predict(processed_data)[0]
            probability = self.model.predict_proba(processed_data)[0]
            
            result = {
                'prediction': 'Churn' if prediction == 1 else 'No Churn',
                'confidence': float(max(probability)),
                'churn_probability': float(probability[1]),
                'no_churn_probability': float(probability[0])
            }
            
            return result
        except Exception as e:
            return {'error': str(e)}, 500
    
    def setup_routes(self):
        """Setup Flask routes"""
        
        @self.app.route('/')
        def index():
            return render_template('index.html')
        
        @self.app.route('/predict', methods=['POST'])
        def predict():
            try:
                data = request.json
                result = self.predict_churn(data)
                
                if isinstance(result, tuple):
                    return jsonify(result[0]), result[1]
                else:
                    return jsonify(result)
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/health')
        def health():
            return jsonify({
                'status': 'healthy',
                'model_loaded': self.model is not None
            })
        
        @self.app.route('/model_info')
        def model_info():
            if self.model:
                return jsonify({
                    'model_type': type(self.model).__name__,
                    'model_loaded': True,
                    'features': getattr(self.model, 'n_features_', 'unknown')
                })
            else:
                return jsonify({'error': 'Model not loaded'}), 500
    
    def run(self, host='0.0.0.0', port=5000, debug=True):
        """Run the Flask application"""
        print(f"🚀 Starting Customer Churn Prediction App...")
        print(f"📱 Open your browser and go to: http://localhost:{port}")
        print(f"📊 Model loaded: {self.model is not None}")
        self.app.run(host=host, port=port, debug=debug)

def main():
    """Main function to run the application"""
    try:
        # Create and run the predictor
        predictor = CustomerChurnPredictor()
        predictor.run()
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        print("💡 Make sure all dependencies are installed:")
        print("   pip install flask pandas scikit-learn joblib")

if __name__ == "__main__":
    main()