# import streamlit as st
# import hashlib
# import base64
# import os
# import pyotp
# import qrcode
# import sqlite3
# from io import BytesIO
# from cryptography.fernet import Fernet

# # Database Connection
# def create_connection():
#     conn = sqlite3.connect("patient_data.db")
#     return conn

# def create_tables():
#     conn = create_connection()
#     cursor = conn.cursor()
#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS Mainpatients (
#             PatientNo TEXT PRIMARY KEY,
#             Name TEXT,
#             Age INTEGER,
#             Gender TEXT,
#             DateOfJoin TEXT,
#             HealthIssue TEXT,
#             PatientCurrentStatus TEXT,
#             PrimaryDisease TEXT,
#             ActualCondition TEXT,
#             BloodGroup TEXT,
#             Height INTEGER,
#             Weight INTEGER,
#             BMI REAL,
#             SmokingHistory TEXT,
#             AlcoholConsumption TEXT,
#             ExerciseFrequency TEXT,
#             BloodPressure TEXT,
#             HeartRate INTEGER,
#             BloodSugarLevel REAL,
#             CholesterolLevel REAL,
#             OxygenSaturation REAL,
#             Temperature REAL
#         )
#     """)
#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS patients (
#             PatientNo TEXT PRIMARY KEY,
#             encrypteddata TEXT
#         )
#     """)
#     conn.commit()
#     conn.close()

# create_tables()

# # Generate or load encryption key
# KEY_FILE = "secret.key"
# if not os.path.exists(KEY_FILE):
#     with open(KEY_FILE, "wb") as key_file:
#         key = Fernet.generate_key()
#         key_file.write(key)

# with open(KEY_FILE, "rb") as key_file:
#     encryption_key = key_file.read()

# cipher = Fernet(encryption_key)

# # Simulated user database
# USER_CREDENTIALS = {
#     "user1": hashlib.sha256("password123".encode()).hexdigest(),
# }

# # Persistent TOTP Secret Key
# TOTP_SECRET_FILE = "totp_secret.key"
# if not os.path.exists(TOTP_SECRET_FILE):
#     with open(TOTP_SECRET_FILE, "w") as f:
#         f.write(pyotp.random_base32())

# with open(TOTP_SECRET_FILE, "r") as f:
#     TOTP_SECRET = f.read().strip()

# totp = pyotp.TOTP(TOTP_SECRET)

# # Generate TOTP QR Code
# def generate_qr_code(secret):
#     uri = totp.provisioning_uri(name="user@example.com", issuer_name="SecureApp")
#     qr = qrcode.make(uri)
#     buf = BytesIO()
#     qr.save(buf, format="PNG")
#     return buf.getvalue()

# # Streamlit UI
# st.title("🔐 Secure Patient Data Management")

# # User Authentication
# st.sidebar.header("Login")
# username = st.sidebar.text_input("Username")
# password = st.sidebar.text_input("Password", type="password")

# if st.sidebar.button("Authenticate"):
#     if username in USER_CREDENTIALS and hashlib.sha256(password.encode()).hexdigest() == USER_CREDENTIALS[username]:
#         st.session_state["authenticated"] = True
#         st.sidebar.success("✅ Authentication Successful")
#     else:
#         st.sidebar.error("❌ Authentication Failed")

# # Two-Factor Authentication (2FA)
# if "authenticated" in st.session_state:
#     st.sidebar.header("Two-Factor Authentication (2FA)")
#     st.sidebar.write("Scan this QR code using Google Authenticator or any TOTP app:")

#     qr_code_image = generate_qr_code(TOTP_SECRET)
#     st.sidebar.image(qr_code_image, caption="Scan QR Code", use_column_width=True)

#     st.sidebar.code(TOTP_SECRET)
#     totp_input = st.sidebar.text_input("Enter 2FA Code")
    
#     if st.sidebar.button("Verify 2FA"):
#         if totp.verify(totp_input):
#             st.session_state["2fa_verified"] = True
#             st.sidebar.success("✅ 2FA Verification Successful")
#         else:
#             st.sidebar.error("❌ Invalid 2FA Code. Ensure your device time is correct.")

# # Secure Patient Data Management
# if "2fa_verified" in st.session_state:
#     st.header("📂 Secure Patient Data Management")
#     with st.form("patient_form"):
#         PatientNo = st.text_input("Patient No (Unique Identifier)")
#         Name = st.text_input("Full Name")
#         Age = st.number_input("Age", min_value=0, max_value=120)
#         Gender = st.selectbox("Gender", ["Male", "Female", "Other"])
#         DateOfJoin = st.date_input("Date of Admission").strftime('%Y-%m-%d')
#         HealthIssue = st.text_input("Health Issue")
#         PatientCurrentStatus = st.selectbox("Current Status", ["Stable", "Critical", "Recovering"])
#         PrimaryDisease = st.text_input("Predicted Disease")
#         ActualCondition = st.text_input("Final Diagnosis")
#         BloodGroup = st.selectbox("Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
#         Height = st.number_input("Height (cm)")
#         Weight = st.number_input("Weight (kg)")
#         BMI = Weight / ((Height / 100) ** 2) if Height > 0 else 0
#         SmokingHistory = st.selectbox("Smoking History", ["Yes", "No", "Occasionally"])
#         AlcoholConsumption = st.selectbox("Alcohol Consumption", ["Yes", "No", "Occasionally"])
#         ExerciseFrequency = st.selectbox("Exercise Frequency", ["None", "Rare", "Moderate", "Frequent"])
#         BloodPressure = st.text_input("Blood Pressure (mmHg)")
#         HeartRate = st.number_input("Heart Rate (bpm)")
#         BloodSugarLevel = st.number_input("Blood Sugar Level (mg/dL)")
#         CholesterolLevel = st.number_input("Cholesterol Level (mg/dL)")
#         OxygenSaturation = st.number_input("Oxygen Saturation (%)")
#         Temperature = st.number_input("Temperature (°C)")
#         submit = st.form_submit_button("Save Encrypted Data")
    
#     if submit:
#         encrypted_data = cipher.encrypt(f"{Name},{Age},{Gender},{DateOfJoin},{HealthIssue},{PatientCurrentStatus},{PrimaryDisease},{ActualCondition},{BloodGroup},{Height},{Weight},{BMI},{SmokingHistory},{AlcoholConsumption},{ExerciseFrequency},{BloodPressure},{HeartRate},{BloodSugarLevel},{CholesterolLevel},{OxygenSaturation},{Temperature}".encode())
#         conn = create_connection()
#         cursor = conn.cursor()
#         cursor.execute("INSERT INTO patients VALUES (?, ?)", (PatientNo, encrypted_data))
#         conn.commit()
#         conn.close()
#         st.success("✅ Patient data encrypted and stored securely!")
    
#     st.subheader("🔓 Retrieve Encrypted Patient Data")
#     conn = create_connection()
#     cursor = conn.cursor()
#     cursor.execute("SELECT PatientNo FROM patients")
#     patient_ids = [row[0] for row in cursor.fetchall()]
#     conn.close()
    
#     selected_patient = st.selectbox("Select Patient No", patient_ids)
#     if st.button("Decrypt & Display Data"):
#         conn = create_connection()
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM patients WHERE PatientNo = ?", (selected_patient,))
#         data = cursor.fetchone()
#         conn.close()
#         decrypted_data = cipher.decrypt(data[1]).decode()
#         st.write(decrypted_data)



import streamlit as st
import hashlib
import base64
import os
import pyotp
import qrcode
import sqlite3
import pandas as pd
from io import BytesIO
from cryptography.fernet import Fernet

# Database Connection
def create_connection():
    conn = sqlite3.connect("patient_data.db")
    return conn

def create_tables():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            PatientNo TEXT PRIMARY KEY,
            EncryptedData BLOB
        )
    """)
    conn.commit()
    conn.close()

create_tables()

# Generate or load encryption key
KEY_FILE = "secret.key"
if not os.path.exists(KEY_FILE):
    with open(KEY_FILE, "wb") as key_file:
        key = Fernet.generate_key()
        key_file.write(key)

with open(KEY_FILE, "rb") as key_file:
    encryption_key = key_file.read()

cipher = Fernet(encryption_key)

# Simulated user database
USER_CREDENTIALS = {
    "user1": hashlib.sha256("password123".encode()).hexdigest(),
    "siri": hashlib.sha256("siri123".encode()).hexdigest(),
    "bunny": hashlib.sha256("bunny123".encode()).hexdigest(),
    "smita": hashlib.sha256("smita123".encode()).hexdigest(),
}

# Persistent TOTP Secret Key
TOTP_SECRET_FILE = "totp_secret.key"
if not os.path.exists(TOTP_SECRET_FILE):
    with open(TOTP_SECRET_FILE, "w") as f:
        f.write(pyotp.random_base32())

with open(TOTP_SECRET_FILE, "r") as f:
    TOTP_SECRET = f.read().strip()

totp = pyotp.TOTP(TOTP_SECRET)

# Generate TOTP QR Code
def generate_qr_code(secret):
    uri = totp.provisioning_uri(name="user@example.com", issuer_name="SecureApp")
    qr = qrcode.make(uri)
    buf = BytesIO()
    qr.save(buf, format="PNG")
    return buf.getvalue()

# Streamlit UI
st.title("🔐 Secure Patient Data Management")

# User Authentication
st.sidebar.header("Login")
username = st.sidebar.text_input("Username")
password = st.sidebar.text_input("Password", type="password")

if st.sidebar.button("Authenticate"):
    if username in USER_CREDENTIALS and hashlib.sha256(password.encode()).hexdigest() == USER_CREDENTIALS[username]:
        st.session_state["authenticated"] = True
        st.sidebar.success("✅ Authentication Successful")
    else:
        st.sidebar.error("❌ Authentication Failed")

# Two-Factor Authentication (2FA)
if "authenticated" in st.session_state:
    st.sidebar.header("Two-Factor Authentication (2FA)")
    st.sidebar.write("Scan this QR code using Google Authenticator or any TOTP app:")

    qr_code_image = generate_qr_code(TOTP_SECRET)
    st.sidebar.image(qr_code_image, caption="Scan QR Code", use_column_width=True)

    st.sidebar.code(TOTP_SECRET)
    totp_input = st.sidebar.text_input("Enter 2FA Code")
    
    if st.sidebar.button("Verify 2FA"):
        if totp.verify(totp_input):
            st.session_state["2fa_verified"] = True
            st.sidebar.success("✅ 2FA Verification Successful")
        else:
            st.sidebar.error("❌ Invalid 2FA Code. Ensure your device time is correct.")

# Secure Patient Data Management
if "2fa_verified" in st.session_state:
    st.header("📂 Secure Patient Data Management")
    with st.form("patient_form"):
        PatientNo = st.text_input("Patient No (Unique Identifier)")
        Name = st.text_input("Full Name")
        Age = st.number_input("Age", min_value=0, max_value=120)
        Gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        DateOfJoin = st.date_input("Date of Admission").strftime('%Y-%m-%d')
        HealthIssue = st.text_input("Health Issue")
        PatientCurrentStatus = st.selectbox("Current Status", ["Stable", "Critical", "Recovering"])
        PrimaryDisease = st.text_input("Predicted Disease")
        ActualCondition = st.text_input("Final Diagnosis")
        BloodGroup = st.selectbox("Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
        Height = st.number_input("Height (cm)")
        Weight = st.number_input("Weight (kg)")
        BMI = Weight / ((Height / 100) ** 2) if Height > 0 else 0
        SmokingHistory = st.selectbox("Smoking History", ["Yes", "No", "Occasionally"])
        AlcoholConsumption = st.selectbox("Alcohol Consumption", ["Yes", "No", "Occasionally"])
        ExerciseFrequency = st.selectbox("Exercise Frequency", ["None", "Rare", "Moderate", "Frequent"])
        BloodPressure = st.text_input("Blood Pressure (mmHg)")
        HeartRate = st.number_input("Heart Rate (bpm)")
        BloodSugarLevel = st.number_input("Blood Sugar Level (mg/dL)")
        CholesterolLevel = st.number_input("Cholesterol Level (mg/dL)")
        OxygenSaturation = st.number_input("Oxygen Saturation (%)")
        Temperature = st.number_input("Temperature (°C)")
        submit = st.form_submit_button("Save Encrypted Data")
    
    if submit:
        encrypted_data = cipher.encrypt(f"{Name},{Age},{Gender},{DateOfJoin},{HealthIssue},{PatientCurrentStatus},{PrimaryDisease},{ActualCondition},{BloodGroup},{Height},{Weight},{BMI},{SmokingHistory},{AlcoholConsumption},{ExerciseFrequency},{BloodPressure},{HeartRate},{BloodSugarLevel},{CholesterolLevel},{OxygenSaturation},{Temperature}".encode())
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO patients VALUES (?, ?)", (PatientNo, encrypted_data))
        conn.commit()
        conn.close()
        st.success("✅ Patient data encrypted and stored securely!")
    
    st.subheader("🔓 Retrieve Encrypted Patient Data")
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT PatientNo FROM patients")
    patient_ids = [row[0] for row in cursor.fetchall()]
    conn.close()
    
    selected_patient = st.selectbox("Select Patient No", patient_ids)
    if st.button("Decrypt & Display Data"):
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM patients WHERE PatientNo = ?", (selected_patient,))
        data = cursor.fetchone()
        conn.close()
        decrypted_data = cipher.decrypt(data[1]).decode()
        patient_info = decrypted_data.split(',')
        columns = ["Name", "Age", "Gender", "Date Of Join", "Health Issue", "Patient Current Status", "Primary Disease", "Actual Condition", "Blood Group", "Height", "Weight", "BMI", "Smoking History", "Alcohol Consumption", "Exercise Frequency", "Blood Pressure", "Heart Rate", "Blood Sugar Level", "Cholesterol Level", "Oxygen Saturation", "Temperature"]
        df = pd.DataFrame([patient_info], columns=columns)
        st.table(df)
