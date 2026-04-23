# # import nltk
# # nltk.download('punkt')

# # from flask import Flask, request, jsonify
# # from flask_cors import CORS
# # import pandas as pd
# # import numpy as np
# # from sklearn.model_selection import train_test_split
# # from sklearn.feature_extraction.text import TfidfVectorizer
# # from sklearn.ensemble import RandomForestClassifier
# # from sklearn.pipeline import Pipeline
# # import joblib
# # import re

# # from nltk.corpus import stopwords
# # from nltk.tokenize import word_tokenize
# # import warnings
# # warnings.filterwarnings('ignore')

# # # Force download properly
# # nltk.download('punkt')
# # nltk.download('punkt_tab')   # 🔥 IMPORTANT FIX
# # nltk.download('stopwords')
# # nltk.download('wordnet')

# # # Force download properly
# # nltk.download('punkt')
# # nltk.download('punkt_tab')   # 🔥 IMPORTANT FIX
# # nltk.download('stopwords')
# # nltk.download('wordnet')

# # # Force download properly
# # nltk.download('punkt')
# # nltk.download('punkt_tab')   # 🔥 IMPORTANT FIX
# # nltk.download('stopwords')
# # nltk.download('wordnet')

# # app = Flask(__name__)
# # CORS(app)

# # @app.route('/')
# # def home():
# #     return "Content Analyzer API is running 🚀"
# # app = Flask(__name__)
# # CORS(app)

# # class ContentAnalyzer:
# #     def __init__(self):
# #         self.model = None
# #         self.vectorizer = TfidfVectorizer(max_features=5000)
# #         self.categories = [
# #             'Normal Discussion',
# #             'Hate Speech',
# #             'Violent Content',
# #             'Harmful Misinformation',
# #             'Radical Rhetoric'
# #         ]
# #         self.stop_words = set(stopwords.words('english'))
# #     def preprocess_text(self, text):
# #         if not isinstance(text, str) or pd.isna(text):
# #             return ""
    
# #         text = text.lower()
# #         text = re.sub(r'http\S+|www\S+|https\S+', '', text)
# #         text = re.sub(r'[^\w\s]', ' ', text)
# #         text = re.sub(r'\d+', '', text)

# #         try:
# #            tokens = text.split()
# #         except LookupError:
# #             nltk.download('punkt')
# #             nltk.download('punkt_tab')
# #             tokens = text.split()

# #         tokens = [word for word in tokens if word not in self.stop_words]
    
# #         return ' '.join(tokens)    

# #     def train_demo_model(self):
# #         """Create a demo model with synthetic data"""
# #         # Synthetic training data for demonstration ONLY
# #         synthetic_data = {
# #             'text': [
# #                 "Let's discuss community development",
# #                 "Peaceful protest is a democratic right",
# #                 "I hate all people from that country",
# #                 "We should attack government buildings",
# #                 "Fake news about election results",
# #                 "Extremist ideology is dangerous",
# #                 "Support local businesses",
# #                 "Violence is never the solution",
# #                 "Spread false information about vaccines",
# #                 "Promote national unity and harmony"
# #             ],
# #             'label': [0, 0, 1, 2, 3, 4, 0, 0, 3, 0]
# #         }
        
# #         df = pd.DataFrame(synthetic_data)
# #         df['cleaned_text'] = df['text'].apply(self.preprocess_text)
        
# #         # Create pipeline
# #         self.model = Pipeline([
# #             ('tfidf', TfidfVectorizer(max_features=1000)),
# #             ('clf', RandomForestClassifier(n_estimators=100, random_state=42))
# #         ])
        
# #         # Train model
# #         X_train, X_test, y_train, y_test = train_test_split(
# #             df['cleaned_text'], df['label'], test_size=0.2, random_state=42
# #         )
        
# #         self.model.fit(X_train, y_train)
# #         joblib.dump(self.model, 'content_model.pkl')
        
# #         return "Demo model trained successfully"
    
# #     def analyze_text(self, text):
# #         """Analyze text content"""
# #         if not self.model:
# #             try:
# #                 self.model = joblib.load('content_model.pkl')
# #             except:
# #                 self.train_demo_model()
        
# #         cleaned_text = self.preprocess_text(text)
        
# #         # Get prediction
# #         prediction = self.model.predict([cleaned_text])[0]
# #         probabilities = self.model.predict_proba([cleaned_text])[0]
        
# #         # Get top keywords
# #         vectorizer = self.model.named_steps['tfidf']
# #         feature_names = vectorizer.get_feature_names_out()
        
# #         analysis_result = {
# #             'predicted_category': self.categories[prediction],
# #             'confidence': float(probabilities[prediction]),
# #             'risk_level': 'Low' if prediction == 0 else 'Medium' if prediction < 3 else 'High',
# #             'analysis': {
# #                 'text_length': len(text),
# #                 'word_count': len(text.split()),
# #                 'has_negative_sentiment': self._check_negative_sentiment(text),
# #                 'has_violent_keywords': self._check_keywords(text, ['attack', 'kill', 'destroy', 'harm']),
# #                 'has_hate_speech': self._check_keywords(text, ['hate', 'racist', 'xenophobic', 'bigot'])
# #             },
# #             'suggested_actions': self._get_suggested_actions(prediction),
# #             'important_keywords': self._extract_keywords(cleaned_text, feature_names, vectorizer)
# #         }
        
# #         return analysis_result
    
# #     def _check_negative_sentiment(self, text):
# #         """Simple negative sentiment check"""
# #         negative_words = ['hate', 'terrible', 'awful', 'bad', 'worst', 'stupid']
# #         return any(word in text.lower() for word in negative_words)
    
# #     def _check_keywords(self, text, keywords):
# #         """Check for specific keywords"""
# #         found = [word for word in keywords if word in text.lower()]
# #         return len(found) > 0
    
# #     def _get_suggested_actions(self, prediction):
# #         """Get suggested actions based on prediction"""
# #         actions = {
# #             0: ["No action needed", "Continue monitoring"],
# #             1: ["Review for hate speech", "Flag for moderator"],
# #             2: ["Immediate review required", "Potential law violation"],
# #             3: ["Fact-check needed", "Mark as potential misinformation"],
# #             4: ["Expert analysis required", "Monitor for escalation"]
# #         }
# #         return actions.get(prediction, ["Review manually"])
    
# #     def _extract_keywords(self, text, feature_names, vectorizer):
# #         """Extract important keywords from text"""
# #         try:
# #             transformed = vectorizer.transform([text])
# #             feature_array = transformed.toarray()[0]
# #             top_indices = feature_array.argsort()[-5:][::-1]
# #             top_keywords = [feature_names[i] for i in top_indices if feature_array[i] > 0]
# #             return top_keywords[:3]
# #         except:
# #             return []

# # # Initialize analyzer
# # analyzer = ContentAnalyzer()
# # analyzer.train_demo_model()

# # @app.route('/analyze', methods=['POST'])
# # def analyze_content():
# #     try:
# #         data = request.json
# #         text = data.get('text', '')
        
# #         if not text or len(text.strip()) < 10:
# #             return jsonify({
# #                 'error': 'Text too short. Minimum 10 characters required.'
# #             }), 400
        
# #         result = analyzer.analyze_text(text)
# #         return jsonify(result)
        
# #     except Exception as e:
# #         return jsonify({'error': str(e)}), 500

# # @app.route('/categories', methods=['GET'])
# # def get_categories():
# #     return jsonify({
# #         'categories': analyzer.categories,
# #         'description': 'Content analysis categories for monitoring purposes'
# #     })

# # @app.route('/health', methods=['GET'])
# # def health_check():
# #     return jsonify({'status': 'healthy', 'model_loaded': analyzer.model is not None})

# # if __name__ == '__main__':
# #     app.run(debug=True, port=5000)

# import nltk
# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.pipeline import Pipeline
# import joblib
# import re
# from nltk.corpus import stopwords
# from nltk.tokenize import word_tokenize
# import warnings

# warnings.filterwarnings('ignore')

# # ✅ Download required NLTK data
# nltk.download('punkt')
# nltk.download('punkt_tab')   # important fix
# nltk.download('stopwords')
# nltk.download('wordnet')

# app = Flask(__name__)
# CORS(app)

# # ✅ Home route (fix 404)
# @app.route('/')
# def home():
#     return "Content Analyzer API is running 🚀"


# class ContentAnalyzer:
#     def __init__(self):
#         self.model = None
#         self.categories = [
#             'Normal Discussion',
#             'Hate Speech',
#             'Violent Content',
#             'Harmful Misinformation',
#             'Radical Rhetoric'
#         ]
#         self.stop_words = set(stopwords.words('english'))

#     def preprocess_text(self, text):
#         """Clean and preprocess text data"""
#         if not isinstance(text, str) or pd.isna(text):
#             return ""

#         text = text.lower()

#         # Remove URLs
#         text = re.sub(r'http\S+|www\S+|https\S+', '', text)

#         # Remove special characters & numbers
#         text = re.sub(r'[^\w\s]', ' ', text)
#         text = re.sub(r'\d+', '', text)

#         # ✅ Tokenization with fallback
#         try:
#             tokens = word_tokenize(text)
#         except:
#             tokens = text.split()   # fallback (very important)

#         # Remove stopwords
#         tokens = [word for word in tokens if word not in self.stop_words]

#         return ' '.join(tokens)

#     def train_demo_model(self):
#         """Create demo model"""
#         data = {
#             'text': [
#                 "Let's discuss community development",
#                 "Peaceful protest is a democratic right",
#                 "I hate all people from that country",
#                 "We should attack government buildings",
#                 "Fake news about election results",
#                 "Extremist ideology is dangerous",
#                 "Support local businesses",
#                 "Violence is never the solution",
#                 "Spread false information about vaccines",
#                 "Promote national unity and harmony"
#             ],
#             'label': [0, 0, 1, 2, 3, 4, 0, 0, 3, 0]
#         }

#         df = pd.DataFrame(data)
#         df['cleaned_text'] = df['text'].apply(self.preprocess_text)

#         self.model = Pipeline([
#             ('tfidf', TfidfVectorizer(max_features=1000)),
#             ('clf', RandomForestClassifier(n_estimators=100, random_state=42))
#         ])

#         X_train, X_test, y_train, y_test = train_test_split(
#             df['cleaned_text'], df['label'], test_size=0.2, random_state=42
#         )

#         self.model.fit(X_train, y_train)

#         joblib.dump(self.model, 'content_model.pkl')

#         return "Model trained successfully"

#     def analyze_text(self, text):
#         """Analyze text"""
#         if not self.model:
#             try:
#                 self.model = joblib.load('content_model.pkl')
#             except:
#                 self.train_demo_model()

#         cleaned_text = self.preprocess_text(text)

#         prediction = self.model.predict([cleaned_text])[0]
#         probabilities = self.model.predict_proba([cleaned_text])[0]

#         vectorizer = self.model.named_steps['tfidf']
#         feature_names = vectorizer.get_feature_names_out()

#         return {
#             'predicted_category': self.categories[prediction],
#             'confidence': float(probabilities[prediction]),
#             'risk_level': 'Low' if prediction == 0 else 'Medium' if prediction < 3 else 'High',
#             'analysis': {
#                 'text_length': len(text),
#                 'word_count': len(text.split()),
#                 'has_negative_sentiment': self._check_negative_sentiment(text),
#                 'has_violent_keywords': self._check_keywords(text, ['attack', 'kill', 'destroy', 'harm']),
#                 'has_hate_speech': self._check_keywords(text, ['hate', 'racist', 'bigot'])
#             },
#             'suggested_actions': self._get_actions(prediction),
#             'important_keywords': self._extract_keywords(cleaned_text, feature_names, vectorizer)
#         }

#     def _check_negative_sentiment(self, text):
#         words = ['hate', 'bad', 'worst', 'stupid']
#         return any(word in text.lower() for word in words)

#     def _check_keywords(self, text, keywords):
#         return any(word in text.lower() for word in keywords)

#     def _get_actions(self, prediction):
#         actions = {
#             0: ["No action needed"],
#             1: ["Review for hate speech"],
#             2: ["Immediate attention required"],
#             3: ["Fact-check required"],
#             4: ["Monitor closely"]
#         }
#         return actions.get(prediction, ["Manual review"])

#     def _extract_keywords(self, text, feature_names, vectorizer):
#         try:
#             transformed = vectorizer.transform([text]).toarray()[0]
#             indices = transformed.argsort()[-5:][::-1]
#             return [feature_names[i] for i in indices if transformed[i] > 0][:3]
#         except:
#             return []


# # ✅ Initialize model
# analyzer = ContentAnalyzer()
# analyzer.train_demo_model()


# @app.route('/analyze', methods=['POST'])
# def analyze():
#     try:
#         data = request.json
#         text = data.get('text', '')

#         if len(text.strip()) < 10:
#             return jsonify({'error': 'Minimum 10 characters required'}), 400

#         result = analyzer.analyze_text(text)
#         return jsonify(result)

#     except Exception as e:
#         return jsonify({'error': str(e)}), 500


# @app.route('/categories', methods=['GET'])
# def categories():
#     return jsonify({'categories': analyzer.categories})


# @app.route('/health', methods=['GET'])
# def health():
#     return jsonify({'status': 'running'})


# # 🚀 Run server
# if __name__ == '__main__':
#     app.run(debug=True, port=5000)


import nltk
from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import joblib
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import warnings

warnings.filterwarnings('ignore')

# Download required NLTK data
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

app = Flask(__name__)
# Update CORS to allow all origins for development
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route('/')
def home():
    return "Content Analyzer API is running 🚀"

class ContentAnalyzer:
    def __init__(self):
        self.model = None
        self.categories = [
            'Normal Discussion',
            'Hate Speech',
            'Violent Content',
            'Harmful Misinformation',
            'Radical Rhetoric'
        ]
        self.stop_words = set(stopwords.words('english'))

    def preprocess_text(self, text):
        if not isinstance(text, str) or pd.isna(text):
            return ""

        text = text.lower()
        text = re.sub(r'http\S+|www\S+|https\S+', '', text)
        text = re.sub(r'[^\w\s]', ' ', text)
        text = re.sub(r'\d+', '', text)

        try:
            tokens = word_tokenize(text)
        except:
            tokens = text.split()

        tokens = [word for word in tokens if word not in self.stop_words]
        return ' '.join(tokens)

    def train_demo_model(self):
        data = {
            'text': [
                "Let's discuss community development",
                "Peaceful protest is a democratic right",
                "I hate all people from that country",
                "We should attack government buildings",
                "Fake news about election results",
                "Extremist ideology is dangerous",
                "Support local businesses",
                "Violence is never the solution",
                "Spread false information about vaccines",
                "Promote national unity and harmony"
            ],
            'label': [0, 0, 1, 2, 3, 4, 0, 0, 3, 0]
        }

        df = pd.DataFrame(data)
        df['cleaned_text'] = df['text'].apply(self.preprocess_text)

        self.model = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000)),
            ('clf', RandomForestClassifier(n_estimators=100, random_state=42))
        ])

        X_train, X_test, y_train, y_test = train_test_split(
            df['cleaned_text'], df['label'], test_size=0.2, random_state=42
        )

        self.model.fit(X_train, y_train)
        joblib.dump(self.model, 'content_model.pkl')
        return "Model trained successfully"

    def analyze_text(self, text):
        if not self.model:
            try:
                self.model = joblib.load('content_model.pkl')
            except:
                self.train_demo_model()

        cleaned_text = self.preprocess_text(text)
        prediction = self.model.predict([cleaned_text])[0]
        probabilities = self.model.predict_proba([cleaned_text])[0]

        vectorizer = self.model.named_steps['tfidf']
        feature_names = vectorizer.get_feature_names_out()

        return {
            'predicted_category': self.categories[prediction],
            'confidence': float(probabilities[prediction]),
            'risk_level': 'Low' if prediction == 0 else 'Medium' if prediction < 3 else 'High',
            'analysis': {
                'text_length': len(text),
                'word_count': len(text.split()),
                'has_negative_sentiment': self._check_negative_sentiment(text),
                'has_violent_keywords': self._check_keywords(text, ['attack', 'kill', 'destroy', 'harm']),
                'has_hate_speech': self._check_keywords(text, ['hate', 'racist', 'bigot'])
            },
            'suggested_actions': self._get_actions(prediction),
            'important_keywords': self._extract_keywords(cleaned_text, feature_names, vectorizer)
        }

    def _check_negative_sentiment(self, text):
        words = ['hate', 'bad', 'worst', 'stupid']
        return any(word in text.lower() for word in words)

    def _check_keywords(self, text, keywords):
        return any(word in text.lower() for word in keywords)

    def _get_actions(self, prediction):
        actions = {
            0: ["No action needed", "Continue monitoring"],
            1: ["Review for hate speech", "Flag for moderator"],
            2: ["Immediate attention required", "Potential law violation"],
            3: ["Fact-check required", "Mark as potential misinformation"],
            4: ["Monitor closely", "Expert analysis required"]
        }
        return actions.get(prediction, ["Manual review"])

    def _extract_keywords(self, text, feature_names, vectorizer):
        try:
            transformed = vectorizer.transform([text]).toarray()[0]
            indices = transformed.argsort()[-5:][::-1]
            return [feature_names[i] for i in indices if transformed[i] > 0][:3]
        except:
            return []

# Initialize model
analyzer = ContentAnalyzer()
analyzer.train_demo_model()

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.json
        text = data.get('text', '')

        if len(text.strip()) < 10:
            return jsonify({'error': 'Minimum 10 characters required'}), 400

        result = analyzer.analyze_text(text)
        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/categories', methods=['GET'])
def categories():
    return jsonify({'categories': analyzer.categories})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'running'})

# Run server
if __name__ == '__main__':
    app.run(debug=True, port=5001, host='0.0.0.0')