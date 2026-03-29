import streamlit as st

st.set_page_config(page_title="🏥 Emergency Care System", page_icon="💉", layout="wide")

st.markdown("<h1 style='text-align:center; color:#2b6777;'>🏥 Emergency Care Priority System</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align:center; color:#555;'>Patient Check-in & Prioritization</h4>", unsafe_allow_html=True)
st.markdown("---")

with st.sidebar:
    st.header("Add New Patient 🩺")
    name = st.text_input("Patient Name")
    severity = st.selectbox("Severity Level", ["Critical 🔴", "Serious 🟠", "Normal 🟢"])
    
    if st.button("➕ Add Patient"):
        severity_number = 1 if "Critical" in severity else 2 if "Serious" in severity else 3
        with open("patients.txt","a") as f:
            f.write(f"{name},{severity_number}\n")
        st.success(f"Patient '{name}' added successfully!")

def load_patients():
    patients = []
    try:
        with open("patients.txt","r") as f:
            for line in f:
                name, sev = line.strip().split(",")
                patients.append({"Name": name, "Severity": int(sev)})
    except FileNotFoundError:
        pass
    patients.sort(key=lambda x: x["Severity"])
    return patients

patients = load_patients()

st.subheader("Patient Queue 🏨")
if patients:
    for p in patients:
        color = "#FF4B4B" if p["Severity"]==1 else "#FFA500" if p["Severity"]==2 else "#52b788"
        st.markdown(f"<p style='color:{color}; font-weight:bold;'>{p['Name']} - {'Critical' if p['Severity']==1 else 'Serious' if p['Severity']==2 else 'Normal'}</p>", unsafe_allow_html=True)
else:
    st.info("No patients in queue")

if st.button("💊 Treat Next Patient"):
    if patients:
        treated = patients.pop(0)
        with open("patients.txt","w") as f:
            for p in patients:
                f.write(f"{p['Name']},{p['Severity']}\n")
        st.success(f"Treated: {treated['Name']}")
    else:
        st.warning("No patients to treat")
