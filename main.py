# prognosis_app.py
import streamlit as st
from typing import List, Dict
from openai import OpenAI  # Updated import for v1.0.0+
import json
from dotenv import load_dotenv
import os
load_dotenv()
st.html('''
    <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Website Banner</title>
    <style>
        /* Banner Styles */
        .banner {
            position: relative;
            width: 100%;
            height: 300px; /* Adjust height as needed */
            background-image: url('https://img.freepik.com/free-vector/healthcare-medical-blue-background-banner_1017-20041.jpg'); 
            background-size: cover;
            background-position: center;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white; /* Text color */
            text-align: center;
            overflow: hidden;
        }
        
        /* Overlay for better text readability */
        .banner-overlay {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            
        }
        
        /* Logo styles */
        .banner-logo {
            position: absolute;
            left: 20px; /* Adjust as needed */
            top: 20%;
            transform: translateY(-50%);
            max-height: 80px; /* Adjust logo size */
            z-index: 2;
        }
        
        /* Content styles */
        .banner-content {
            position: relative;
            z-index: 1;
            max-width: 800px;
            padding: 20px;
        }
        
        .banner-title {
            font-size: 3em;
            margin-bottom: 20px;
            text-shadow: 4px 4px 4px rgba(0, 0, 0, 0.5);
        }
        
        .banner-subtitle {
            font-size: 2.2em;
            margin-bottom: 30px;
            text-shadow: 3px 3px 3px rgba(0, 0, 0, 0.5);
        }
    </style>
</head>
<body>
    <div class="banner">
        <!-- Overlay for better text readability -->
        <div class="banner-overlay"></div>
        
        <!-- Logo on the left -->
        <img src="/app/static/SP11.png" alt="Company Logo" class="banner-logo">
        
        <!-- Centered content -->
        <div class="banner-content">
            <h1 class="banner-title">Welcome to 🩺 PROGNOSIS</h1>
            <p class="banner-subtitle">AI-Powered Disease Prediction System</p>
        </div>
    </div>
</body>
</html>

''')

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))  # or st.secrets["OPENAI_API_KEY"]

# Sample data for demonstration
SAMPLE_DATA = {
    "Impetigo": {
        "symptoms": ["red sores", "itchy rash", "honey-colored crusts", "skin lesions", "swollen lymph nodes"],
        "description": "Impetigo is a common and highly contagious skin infection that mainly affects infants and children."
    },
    "GERD": {
        "symptoms": ["heartburn", "regurgitation", "difficulty swallowing", "chest pain", "chronic cough"],
        "description": "Gastroesophageal reflux disease (GERD) occurs when stomach acid frequently flows back into the tube connecting your mouth and stomach."
    },
    "Psoriasis": {
        "symptoms": ["red patches of skin", "silvery scales", "dry cracked skin", "itching", "burning sensation"],
        "description": "Psoriasis is a skin disease that causes red, itchy scaly patches, most commonly on the knees, elbows, trunk and scalp."
    }
}

# Function to get disease prediction from LLM (updated for OpenAI v1.0.0+)
def predict_disease(symptoms: List[str]) -> Dict:
    symptom_str = ", ".join(symptoms)
    prompt = f"""
    Based on the following symptoms: {symptom_str}, predict the most likely disease.
    Return the response in JSON format with the following structure:
    {{
        "disease": "disease name",
        "description": "brief description of the disease",
        "certainty": "percentage certainty of the prediction",
        "recommendation": "brief recommendation for next steps"
    }}
    Be specific with medical terminology but keep descriptions patient-friendly.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a medical expert assistant that predicts diseases based on symptoms. Provide accurate but cautious diagnoses."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            response_format={ "type": "json_object" }  # Ensure JSON output
        )
        
        # Updated response parsing for v1.0.0+
        result = json.loads(response.choices[0].message.content)
        return result
    except json.JSONDecodeError:
        # Fallback if JSON parsing fails
        return {
            "disease": "Unknown",
            "description": "Could not determine disease from symptoms",
            "certainty": "0%",
            "recommendation": "Please consult a healthcare professional with these symptoms"
        }
    except Exception as e:
        st.error(f"Error in prediction: {str(e)}")
        return {
            "disease": "Error",
            "description": "Prediction service unavailable",
            "certainty": "N/A",
            "recommendation": "Try again later or consult a doctor"
        }

# Streamlit UI
def main():
    st.set_page_config(layout="wide", page_title="PROGNOSIS - Disease Prediction", page_icon="🏥")
    st.write("**Prognosis** is an intelligent AI-driven health application designed to guide you in understanding possible conditions based on your symptoms. With just a few clicks, you can check symptoms, learn about potential diseases, and get tailored health recommendations—all from the comfort of your home.")
    col1, col2 = st.columns([2,1])
    with col1: 
        st.subheader("Predict your disease on the basis of selected symptoms")
        # Create a multi-select for symptoms
        all_symptoms = set()
        for disease in SAMPLE_DATA.values():
            all_symptoms.update(disease["symptoms"])
        
        selected_symptoms = st.multiselect(
            "Select your symptoms from the list below to get a potential diagnosis:",
            sorted(all_symptoms),
            placeholder="Choose symptoms..."
        )
        
        # Prediction button
        if st.button("Get Prediction", type="primary"):
            if not selected_symptoms:
                st.warning("Please select at least one symptom")
                return
            
            with st.spinner("Analyzing symptoms with AI..."):
                prediction = predict_disease(selected_symptoms)
                #st.write(prediction)
                
                # Results display
                st.subheader("Prediction Results")
                # Main prediction card
                st.markdown(f''':blue[*Predicted Condition*] : :red[**{prediction["disease"]}**]''')
                st.markdown(f''':blue[*Confidence*] : :red[**{prediction["certainty"]}**]''')
                #a, b = st.columns([3, 1])
                #a.metric("Predicted Condition", prediction["disease"], border=True)
                #b.metric("Confidence", prediction["certainty"], border=True)
                
                # Details expander
                with st.expander("**Details about the prediction**"):
                    st.write(f"**Description:** {prediction['description']}")
                    st.write(f"**Recommendation:** {prediction['recommendation']}")
                    
                    # Show matching sample data if available
                    if prediction["disease"] in SAMPLE_DATA:
                        st.divider()
                        st.write(f"**Sample symptoms for {prediction['disease']}:**")
                        st.write(", ".join(SAMPLE_DATA[prediction["disease"]]["symptoms"]))
    with col2:
         # Add sample symptom buttons
        st.subheader("Sample Symptom Combinations")
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("Impetigo Symptoms", help="Common symptoms of Impetigo"):
                selected_symptoms = SAMPLE_DATA["Impetigo"]["symptoms"]
        with col2:
            if st.button("GERD Symptoms", help="Common symptoms of GERD"):
                selected_symptoms = SAMPLE_DATA["GERD"]["symptoms"]
        with col3:
            if st.button("Psoriasis Symptoms", help="Common symptoms of Psoriasis"):
                selected_symptoms = SAMPLE_DATA["Psoriasis"]["symptoms"]
        
        # Display selected symptoms
        if selected_symptoms:
            st.write("**Selected Symptoms:**", ", ".join(selected_symptoms))


if __name__ == "__main__":
    # Disclaimer
    #st.warning("""⚠️ This is for informational purposes only. Not a substitute for professional medical advice. Always consult a healthcare provider for proper diagnosis and treatment.""")
    main()
# --- FOOTER ---
st.markdown("---")
st.markdown("⚠️ Disclaimer: Prognosis not a substitute for professional medical advice. Always consult a doctor for serious or persistent health concerns.")    