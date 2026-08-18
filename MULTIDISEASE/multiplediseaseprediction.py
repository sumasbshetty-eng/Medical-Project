import pickle
import streamlit as st
from streamlit_option_menu import option_menu


# ---------------- LOAD MODELS ----------------

diabetes_model = pickle.load(open('diabetes_model.sav', 'rb'))
heart_disease_model = pickle.load(open('heart_disease_model.sav', 'rb'))
parkinsons_model = pickle.load(open('parkinsons_model.sav', 'rb'))


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Multiple Disease Prediction System",
    page_icon="🏥",
    layout="wide"
)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    selected = option_menu(
        'Multiple Disease Prediction System',
        [
            'Diabetes Prediction',
            'Heart Disease Prediction',
            'Parkinsons Prediction',
            'Sign out'
        ],
        icons=[
            'activity',
            'heart',
            'person',
            'box-arrow-right'
        ],
        default_index=0
    )


st.title("Multiple Disease Prediction System")


# ---------------- DIABETES ----------------

if selected == 'Diabetes Prediction':

    st.subheader("Diabetes Prediction")


    col1, col2, col3 = st.columns(3)


    with col1:
        Pregnancies = st.number_input(
            "Number of Pregnancies",
            min_value=0
        )

    with col2:
        Glucose = st.number_input(
            "Glucose Level",
            min_value=0
        )

    with col3:
        BloodPressure = st.number_input(
            "Blood Pressure",
            min_value=0
        )


    with col1:
        SkinThickness = st.number_input(
            "Skin Thickness",
            min_value=0
        )

    with col2:
        Insulin = st.number_input(
            "Insulin Level",
            min_value=0
        )

    with col3:
        BMI = st.number_input(
            "BMI",
            min_value=0.0
        )


    with col1:
        DiabetesPedigreeFunction = st.number_input(
            "Diabetes Pedigree Function",
            min_value=0.0
        )

    with col2:
        Age = st.number_input(
            "Age",
            min_value=1
        )


    if st.button("Diabetes Test Result"):


        diab_prediction = diabetes_model.predict([[
            Pregnancies,
            Glucose,
            BloodPressure,
            SkinThickness,
            Insulin,
            BMI,
            DiabetesPedigreeFunction,
            Age
        ]])


        if diab_prediction[0] == 1:
            st.error(
                "The person is diabetic"
            )
        else:
            st.success(
                "The person is not diabetic"
            )
# ---------------- HEART DISEASE ----------------

if selected == 'Heart Disease Prediction':

    st.subheader("Heart Disease Prediction")


    col1, col2, col3 = st.columns(3)


    with col1:
        age = st.number_input(
            "Age",
            min_value=1
        )

    with col2:
        sex = st.number_input(
            "Sex (0 = Female, 1 = Male)",
            min_value=0,
            max_value=1
        )

    with col3:
        cp = st.number_input(
            "Chest Pain Type",
            min_value=0
        )


    with col1:
        trestbps = st.number_input(
            "Resting Blood Pressure",
            min_value=0
        )

    with col2:
        chol = st.number_input(
            "Serum Cholesterol",
            min_value=0
        )

    with col3:
        fbs = st.number_input(
            "Fasting Blood Sugar > 120 mg/dl",
            min_value=0,
            max_value=1
        )


    with col1:
        restecg = st.number_input(
            "Resting ECG Results",
            min_value=0
        )

    with col2:
        thalach = st.number_input(
            "Maximum Heart Rate Achieved",
            min_value=0
        )

    with col3:
        exang = st.number_input(
            "Exercise Induced Angina",
            min_value=0,
            max_value=1
        )


    with col1:
        oldpeak = st.number_input(
            "ST Depression",
            min_value=0.0,
            step=0.1
        )

    with col2:
        slope = st.number_input(
            "Slope of Peak Exercise ST Segment",
            min_value=0
        )

    with col3:
        ca = st.number_input(
            "Number of Major Vessels",
            min_value=0
        )


    with col1:
        thal = st.number_input(
            "Thal (0=Normal, 1=Fixed Defect, 2=Reversible)",
            min_value=0
        )


    if st.button("Heart Disease Test Result"):


        heart_prediction = heart_disease_model.predict([[
            age,
            sex,
            cp,
            trestbps,
            chol,
            fbs,
            restecg,
            thalach,
            exang,
            oldpeak,
            slope,
            ca,
            thal
        ]])


        if heart_prediction[0] == 1:

            st.error(
                "The person is having heart disease"
            )

        else:

            st.success(
                "The person does not have any heart disease"
            )
# ---------------- PARKINSON'S DISEASE ----------------

if selected == "Parkinsons Prediction":

    st.subheader("Parkinson's Disease Prediction")


    col1, col2, col3, col4, col5 = st.columns(5)


    with col1:
        fo = st.number_input("MDVP:Fo(Hz)", value=0.0)

    with col2:
        fhi = st.number_input("MDVP:Fhi(Hz)", value=0.0)

    with col3:
        flo = st.number_input("MDVP:Flo(Hz)", value=0.0)

    with col4:
        Jitter_percent = st.number_input("MDVP:Jitter(%)", value=0.0)

    with col5:
        Jitter_Abs = st.number_input("MDVP:Jitter(Abs)", value=0.0)


    with col1:
        RAP = st.number_input("MDVP:RAP", value=0.0)

    with col2:
        PPQ = st.number_input("MDVP:PPQ", value=0.0)

    with col3:
        DDP = st.number_input("Jitter:DDP", value=0.0)

    with col4:
        Shimmer = st.number_input("MDVP:Shimmer", value=0.0)

    with col5:
        Shimmer_dB = st.number_input("MDVP:Shimmer(dB)", value=0.0)


    with col1:
        APQ3 = st.number_input("Shimmer:APQ3", value=0.0)

    with col2:
        APQ5 = st.number_input("Shimmer:APQ5", value=0.0)

    with col3:
        APQ = st.number_input("MDVP:APQ", value=0.0)

    with col4:
        DDA = st.number_input("Shimmer:DDA", value=0.0)

    with col5:
        NHR = st.number_input("NHR", value=0.0)


    with col1:
        HNR = st.number_input("HNR", value=0.0)

    with col2:
        RPDE = st.number_input("RPDE", value=0.0)

    with col3:
        DFA = st.number_input("DFA", value=0.0)

    with col4:
        spread1 = st.number_input("spread1", value=0.0)

    with col5:
        spread2 = st.number_input("spread2", value=0.0)


    with col1:
        D2 = st.number_input("D2", value=0.0)

    with col2:
        PPE = st.number_input("PPE", value=0.0)



    if st.button("Parkinson's Test Result"):


        parkinsons_prediction = parkinsons_model.predict([[
            fo,
            fhi,
            flo,
            Jitter_percent,
            Jitter_Abs,
            RAP,
            PPQ,
            DDP,
            Shimmer,
            Shimmer_dB,
            APQ3,
            APQ5,
            APQ,
            DDA,
            NHR,
            HNR,
            RPDE,
            DFA,
            spread1,
            spread2,
            D2,
            PPE
        ]])


        if parkinsons_prediction[0] == 1:

            st.error(
                "The person has Parkinson's disease"
            )

        else:

            st.success(
                "The person does not have Parkinson's disease"
            )



# ---------------- BACKGROUND IMAGE ----------------


def set_bg_from_url(url):

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("{url}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


set_bg_from_url(
    "https://images.everydayhealth.com/homepage/health-topics-2.jpg?w=768"
)