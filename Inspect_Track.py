import streamlit as st
import pandas as pd
import sqlite3
import json

# Initialize session state
if "inspection_data" not in st.session_state:
    st.session_state.inspection_data = {
        "building_info": {},
        "risk_radar": {},
        "machine_monitor": {},
        "safe_site": {},
        "check_mate": {},
        "eco_guard": {},
        "assessment_summary": {}
    }

if "current_page" not in st.session_state:
    st.session_state.current_page = "home"

if "all_inspections" not in st.session_state:
    st.session_state.all_inspections = []

# Helper Functions
def navigate_to(page):
    st.session_state.current_page = page

def calculate_results():
    """Calculate the tally for each category and store in assessment_summary."""
    data = st.session_state.inspection_data
    summary = {
        "Risk Radar": sum(1 for v in data["risk_radar"].values() if v == "Yes"),
        "Machine Monitor": sum(1 for v in data["machine_monitor"].values() if v == "Yes"),
        "Safe Site": sum(1 for v in data["safe_site"].values() if v == "Yes"),
        "Check Mate": sum(1 for v in data["check_mate"].values() if v == "Yes"),
        "Eco Guard": sum(1 for v in data["eco_guard"].values() if v == "Yes"),
    }
    st.session_state.inspection_data["assessment_summary"] = summary

def tally_responses(category, responses):
    """Tally responses and provide an assessment."""
    yes_count = sum(1 for response in responses.values() if response == "Yes")
    no_count = sum(1 for response in responses.values() if response == "No")

    assessment_summary = f"No. of 'Yes' Responses: {yes_count}\nNo. of 'No' Responses: {no_count}\n"
    
    total_responses = yes_count + no_count

    if total_responses == 0:
        assessment = "NO RESPONSE"
        recommendation = "No responses were provided. Please ensure all questions are answered."
    elif yes_count == total_responses:
        assessment = "VERY UNSAFE"
        recommendation = "Immediate action is necessary to address these risks and ensure safety."
    elif yes_count == total_responses - 1:
        assessment = "UNSAFE"
        recommendation = "Significant hazards detected. Take action promptly to resolve these issues."
    elif yes_count >= total_responses // 2:
        assessment = "MODERATE"
        recommendation = "Moderate risks identified. Implement corrective actions to ensure safety."
    elif yes_count == 1:
        assessment = "SAFE"
        recommendation = "Your site is generally safe, with minor improvements needed."
    else:
        assessment = "VERY SAFE"
        recommendation = "Excellent safety measures are in place. Keep up the good work."

    # Store the assessment results in inspection_data
    building_name = st.session_state.inspection_data["building_info"].get("building_name", "Unnamed Building")
    st.session_state.inspection_data["assessment_summary"][category] = {
        "assessment_summary": assessment_summary,
        "assessment": assessment,
        "recommendation": recommendation,
        "responses": responses,
    }

    st.write(f"### {category} Assessment Summary")
    st.write(assessment_summary)
    st.write(f"**{category} Assessment: {assessment}**")
    st.write(recommendation)
    st.success(f"{category} Assessment stored in inspection notes!")

# Main Pages
def home():
    st.title("InspectTrack - Safety Inspection System")
    st.write("A streamlined tool for conducting safety inspections.")

    if st.button("Start Inspection"):
        navigate_to("inspection_setup")
        st.rerun()

    if st.button("About Us"):
        navigate_to("about_us")
        st.rerun()

    if st.button("Exit"):
        navigate_to("exit_page")  
        st.rerun()
def inspection_setup():
    st.title("INSPECTLOG: Inspection Details")
    st.write("Enter the details of the building and inspection.")

    # Building Information
    building_name = st.text_input("Building Name", st.session_state.inspection_data["building_info"].get("building_name", ""))
    inspector_name = st.text_input("Inspector Name", st.session_state.inspection_data["building_info"].get("inspector_name", ""))
    inspection_date = st.date_input("Inspection Date", st.session_state.inspection_data["building_info"].get("inspection_date", None))

    # Save inputs to session state
    st.session_state.inspection_data["building_info"] = {
        "building_name": building_name,
        "inspector_name": inspector_name,
        "inspection_date": inspection_date,
    }

    # Navigation
    if st.button("Next"):
        navigate_to("category_selection")
        st.rerun()
        
def category_selection():
    st.title("Select Inspection Category")
    st.write("Choose a category to begin the inspection.")

    # Category Selection Buttons
    if st.button("Risk Radar"):
        navigate_to("risk_radar")
        st.rerun()

    if st.button("Machine Monitor"):
        navigate_to("machine_monitor")
        st.rerun()

    if st.button("Safe Site"):
        navigate_to("safe_site")
        st.rerun()

    if st.button("Check Mate"):
        navigate_to("check_mate")
        st.rerun()

    if st.button("Eco Guard"):
        navigate_to("eco_guard")
        st.rerun()

    if st.button("Submit Inspection Assessment"):
       navigate_to("submit_inspection_assessment")
       st.rerun()

    # View All Inspections Button
    if st.button("View All Inspections"):
        navigate_to("view_all_inspections")
        st.rerun()

     # Exit Button
    if st.button("Exit"):
        navigate_to("home")
        st.rerun()

def exit_page():
    st.title("Thank You for Using InspectTrack!")
    st.write("""
        Your commitment to safety is truly appreciated. 
        By using InspectTrack, you've taken a significant step towards creating a safer and more efficient workplace.
        \nWe hope our system has been helpful in achieving your safety goals.
        \n\nStay safe, and we are looking forward to assist you again in the future!
    """)


# Individual Categories
def risk_radar():
    st.title("Risk Radar: Hazardous Risk Detection")

    # Questions for Risk Radar category with recommendations and good practices
    st.write("### 1. Is there a visible risk of fire on the site?")
    r1 = st.radio("", ["Yes", "No"], key="r1")
    if r1 == "Yes":
        st.write("**Recommendation:** Ensure fire extinguishers and fire safety protocols are in place.")
    elif r1 == "No":
        st.write("**Good Practice:** Maintain fire safety equipment and protocols.")

    st.write("### 2. Are there any chemical hazards on site?")
    r2 = st.radio("", ["Yes", "No"], key="r2")
    if r2 == "Yes":
        st.write("**Recommendation:** Ensure proper storage and handling of chemicals. Provide PPE for workers.")
    elif r2 == "No":
        st.write("**Good Practice:** Regularly check that no hazardous chemicals are present.")

    st.write("### 3. Are electrical hazards present on site?")
    r3 = st.radio("", ["Yes", "No"], key="r3")
    if r3 == "Yes":
        st.write("**Recommendation:** Ensure all electrical systems are inspected regularly and that PPE is used.")
    elif r3 == "No":
        st.write("**Good Practice:** Keep electrical systems well-maintained to prevent hazards.")

    st.write("### 4. Does the site have outdated security protocols or lack regular updates?")
    r4 = st.radio("", ["Yes", "No"], key="r4")
    if r4 == "Yes":
        st.write("**Recommendation:** Immediately update the site's security protocols and implement regular updates to protect against emerging threats and vulnerabilities.")
    elif r4 == "No":
        st.write("**Good Practice:** Ensure that the site is regularly updated with the latest security protocols to minimize potential risks and protect user data.")

    st.write("### 5. Are there any visible physical hazards, such as uneven surfaces or unsecured objects, that could pose risks to personnel or equipment?")
    r5 = st.radio("", ["Yes", "No"], key="r5")
    if r5 == "Yes":
        st.write("**Recommendation:** Regularly inspect the site to fix physical hazards and ensure a safe environment for personnel and equipment.")
    elif r5 == "No":
        st.write("**Good Practice:** Ensure that any potential physical hazards are promptly identified and corrected to maintain a safe and secure site.")

    # Store responses
    risk_responses = {
        "fire_risk": r1,
        "chemical_hazards": r2,
        "electrical_hazards": r3,
        "cybersecurity_hazards": r4,
        "physical_hazards": r5
    }

    # Submit and Exit buttons
    if st.button("Submit Risk Radar Assessment"):
        tally_responses("Risk Radar", risk_responses)
        navigate_to("category_selection")

    if st.button("Done"):
        navigate_to("category_selection")
        st.rerun()

def machine_monitor():
    st.title("Machinery Monitor: Equipment Safety Assessor")

    # Questions for Machine Monitor category with recommendations and good practices
    st.write("### 1. Is the machine showing signs of malfunction or failure during regular use?")
    m1 = st.radio("", ["Yes", "No"], key="m1")
    if m1 == "Yes":
        st.write("**Recommendation:** Immediately repair or replace any malfunctioning machine parts and ensure regular maintenance to prevent further breakdowns.")
    elif m1 == "No":
        st.write("**Good Practice:** Promptly address any signs of machine malfunction to avoid downtime and ensure smooth operation.")

    st.write("### 2. Is the machine operating without proper safety guards or emergency shut-off mechanisms?")
    m2 = st.radio("", ["Yes", "No"], key="m2")
    if m2 == "Yes":
        st.write("**Recommendation:** Install the necessary safety guards and emergency shut-off mechanisms to ensure the machine operates safely and complies with safety standards.")
    elif m2 == "No":
        st.write("**Good Practice:** Ensure that machines are equipped with proper safety guards and emergency shut-off mechanisms to protect operators and prevent accidents.")

    st.write("### 3. Are operators ignoring regular maintenance checks or operating the machine beyond its recommended limits?")
    m3 = st.radio("", ["Yes", "No"], key="m3")
    if m3 == "Yes":
        st.write("**Recommendation:** Ensure operators follow maintenance schedules and adhere to the manufacturer’s guidelines to prevent overuse and maintain optimal machine performance.")
    elif m3 == "No":
        st.write("**Good Practice:** Always ensure that operators are properly trained and follow safety protocols to prevent accidents and ensure the machinery operates safely.")

    st.write("### 4. Are machines being used without proper calibration, leading to potential inaccuracies or inefficiencies?")
    m4 = st.radio("", ["Yes", "No"], key="m4")
    if m4 == "Yes":
        st.write("**Recommendation:** Regularly calibrate machines to ensure precise operation and prevent potential issues that could affect production quality.")
    elif m4 == "No":
        st.write("**Good Practice:** Ensure machines are regularly calibrated according to manufacturer guidelines to maintain accuracy and optimal performance.")

    st.write("### 5. Are machine warnings and error messages being ignored or left unresolved?")
    m5 = st.radio("", ["Yes", "No"], key="m5")
    if m5 == "Yes":
        st.write("**Recommendation:** Immediately address and resolve any machine warnings or error messages to prevent further issues and ensure continuous, safe operation.")
    elif m5 == "No":
        st.write("**Good Practice:** Always prioritize resolving machine warnings and error messages promptly to avoid downtime and maintain safe operations.")

    # Store responses
    machine_responses = {"machine_inspection": m1, "machine_safety_guards": m2, "maintenance_checks": m3, "machine_calibration": m4, "error_messages": m5}

    # Submit and Exit buttons
    if st.button("Submit Machine Monitor Assessment"):
        tally_responses("Machine Monitor", machine_responses)
        navigate_to("category_selection")

    if st.button("Done"):
        navigate_to("category_selection")
        st.rerun()

def safe_site():
    st.title("Safe Site: Workplace Condition Evaluator")

    # Questions for Safe Site category with recommendations and good practices
    st.write("### 1. Do walkways have uneven surfaces that could potentially lead to trips or falls?")
    s1 = st.radio("", ["Yes", "No"], key="s1")
    if s1 == "Yes":
        st.write("**Recommendation:** Remove any obstacles immediately and ensure walkways are kept clear at all times.")
    elif s1 == "No":
        st.write("**Good Practice:** Keep walkways regularly cleared to ensure safe passage.")

    st.write("### 2. Are emergency exits blocked or obstructed by stored materials or equipment, making them difficult to access in case of an emergency?")
    s2 = st.radio("", ["Yes", "No"], key="s2")
    if s2 == "Yes":
        st.write("**Recommendation:** Ensure that emergency exits are always accessible and free of obstructions.")
    elif s2 == "No":
        st.write("**Good Practice:** Regularly check that all exits remain accessible and unblocked.")

    st.write("### 3. Are weather conditions impacting safety on the site?")
    s3 = st.radio("", ["Yes", "No"], key="s3")
    if s3 == "Yes":
        st.write("**Recommendation:** Consider pausing work during extreme weather and ensure workers are informed of safety protocols.")
    elif s3 == "No":
        st.write("**Good Practice:** Monitor weather conditions regularly and take appropriate actions.")

    st.write("### 4. Are the rest areas located in hazardous areas, such as near machinery or high-traffic zones?")
    s4 = st.radio("", ["Yes", "No"], key="s4")
    if s4 == "Yes":
        st.write("**Recommendation:** Relocate rest areas to safer, low-traffic zones away from machinery and potential hazards to ensure worker safety during breaks.")
    elif s4 == "No":
        st.write("**Good Practice:** Ensure rest areas are free from hazards and provide proper shelter.")

    st.write("### 5. Are ventilation systems functioning, despite being insufficient or in need of maintenance in enclosed workspaces?")
    s5 = st.radio("", ["Yes", "No"], key="s5")
    if s5 == "Yes":
        st.write("**Recommendation:** Install or repair ventilation systems to ensure adequate air circulation in confined spaces.")
    elif s5 == "No":
        st.write("**Good Practice:** Regularly inspect ventilation systems to maintain proper airflow and avoid hazardous build-up.")

    # Store responses
    safe_site_responses = {"uneven_walkways": s1, "emergency_exit_blocked": s2, "weather_conditions": s3, "rest_area_safety": s4, "ventilation_systems": s5}

    # Submit and Exit buttons
    if st.button("Submit Safe Site Assessment"):
        tally_responses("Safe Site", safe_site_responses)
        navigate_to("category_selection")

    if st.button("Done"):
        navigate_to("category_selection")
        st.rerun()

def check_mate():
    st.title("Check Mate: Inspection Task Manager")

    # Questions for Check Mate category with recommendations and good practices
    st.write("### 1. Are scheduled safety inspections being delayed or missed, despite being required on time?")
    c1 = st.radio("", ["Yes", "No"], key="c1")
    if c1 == "Yes":
        st.write("**Recommendation:** Schedule inspections immediately and ensure timely completion.")
    elif c1 == "No":
        st.write("**Good Practice:** Ensure all inspections are followed up with actionable steps.")

    st.write("### 2. Are inspection reports improperly logged or difficult to access when needed?")
    c2 = st.radio("", ["Yes", "No"], key="c2")
    if c2 == "Yes":
        st.write("**Recommendation:** Digitize and organize reports to ensure that future inspections are well-documented.")
    elif c2 == "No":
        st.write("**Good Practice:** Make sure reports are stored digitally for easy access and review.")

    st.write("### 3. Have corrective actions been overlooked or not assigned to all identified issues?")
    c3 = st.radio("", ["Yes", "No"], key="c3")
    if c3 == "Yes":
        st.write("**Recommendation:** Assign corrective actions to responsible personnel and set deadlines for resolution.")
    elif c3 == "No":
        st.write("**Good Practice:** Track and monitor the progress of each corrective action until completion.")

    st.write("### 4. Are there unresolved safety concerns from previous inspections that have not been addressed?")
    c4 = st.radio("", ["Yes", "No"], key="c4")
    if c4 == "Yes":
        st.write("**Recommendation:** Prioritize resolving any outstanding safety concerns and report progress to site management.")
    elif c4 == "No":
        st.write("**Good Practice:** Ensure that all safety concerns from previous inspections are promptly addressed and resolved to maintain a safe work environment.")

    st.write("### 5. Are safety signs and warnings posted, even though they may be outdated or in poor condition?")
    c5 = st.radio("", ["Yes", "No"], key="c5")
    if c5 == "Yes":
        st.write("**Recommendation:** Regularly update and maintain safety signs and warnings to ensure they are clear, visible, and effective in communicating potential hazards to all workers.")
    elif c5 == "No":
        st.write("**Good Practice:** Ensure safety signs and warnings are kept up-to-date and in good condition to effectively guide workers and prevent accidents.")

    # Store responses
    check_mate_responses = {
        "safety_inspections_delayed": c1,
        "inspection_reports_accessibility": c2,
        "corrective_actions_overlooked": c3,
        "unresolved_safety_concerns": c4,
        "safety_signs_outdated": c5,
    }

    # Submit and Exit buttons
    if st.button("Submit Check Mate Assessment"):
        tally_responses("Check Mate", check_mate_responses)
        navigate_to("category_selection")

    if st.button("Done"):
        navigate_to("category_selection")
        st.rerun()

def eco_guard():
    st.title("Eco Guard: Environmental Safety Inspector")

    # Questions for Eco Guard category with recommendations and good practices
    st.write("### 1. Are there any risks from nearby bodies of water, such as flooding?")
    e1 = st.radio("", ["Yes", "No"], key="e1")
    if e1 == "Yes":
        st.write("**Recommendation:** Implement flood control measures and monitor water levels closely.")
    elif e1 == "No":
        st.write("**Good Practice:** Assess potential risks from nearby bodies of water regularly.")

    st.write("### 2. Are hazardous materials being disposed of or stored without proper waste management procedures on-site?")
    e2 = st.radio("", ["Yes", "No"], key="e2")
    if e2 == "Yes":
        st.write("**Recommendation:** Set up waste management systems for safe disposal of hazardous materials.")
    elif e2 == "No":
        st.write("**Good Practice:** Ensure that hazardous waste is stored and disposed of in accordance with safety regulations.")

    st.write("### 3. Are noise levels exceeding safe limits for workers and surrounding areas?")
    e3 = st.radio("", ["Yes", "No"], key="e3")
    if e3 == "Yes":
        st.write("**Recommendation:** Monitor noise levels and provide workers with ear protection if necessary.")
    elif e3 == "No":
        st.write("**Good Practice:** Continue monitoring to ensure noise levels remain within safe limits.")

    st.write("### 4. Are there environmental hazards, such as wildlife or harmful plants, present on-site?")
    e4 = st.radio("", ["Yes", "No"], key="e4")
    if e4 == "Yes":
        st.write("**Recommendation:** Inform workers of potential wildlife dangers and install warning systems if necessary.")
    elif e4 == "No":
        st.write("**Good Practice:** Regularly assess the site for environmental hazards and implement measures to mitigate risks.")

    st.write("### 5. Are there uncontrolled emissions or spills on-site that could harm the environment or workers?")
    e5 = st.radio("", ["Yes", "No"], key="e5")
    if e5 == "Yes":
        st.write("**Recommendation:** Implement a strict monitoring and response plan for emissions and spills.")
    elif e5 == "No":
        st.write("**Good Practice:** Regularly inspect and maintain equipment to prevent emissions and spills.")

    # Store responses
    eco_guard_responses = {
        "flood_risks": e1,
        "hazardous_materials": e2,
        "noise_levels": e3,
        "environmental_hazards": e4,
        "emissions_spills": e5
    }

    # Submit and Exit buttons
    if st.button("Submit Eco Guard Assessment"):
        tally_responses("Eco Guard", eco_guard_responses)
        navigate_to("category_selection")

    if st.button("Done"):
        navigate_to("category_selection")
        st.rerun()

def view_all_inspections():
    st.title("All Inspections")
    
    # Load inspections from SQLite (ensures data is fresh and doesn't get appended redundantly)
    all_inspections = load_inspections_from_db()

    if not all_inspections:
        st.write("No inspections have been conducted yet.")
    else:
        # Get unique building names
        buildings = list({inspection["Building Name"] for inspection in all_inspections})
        selected_building = st.selectbox("Select a Building to View Inspections", buildings)
        
        if selected_building:
            # Filter inspections for the selected building
            filtered_inspections = [inspection for inspection in all_inspections if inspection["Building Name"] == selected_building]
            
            st.write(f"### Inspections for {selected_building}")
            
            # Prepare the inspection data with inspector name and date
            inspection_data = []
            for inspection in filtered_inspections:
                # We will now make sure we're not double-adding anything
                inspector_name = inspection.get("Inspector Name", "Unknown")
                inspection_date = inspection.get("Inspection Date", "Unknown")
                for result in inspection["Assessment Summary"]:
                    # Check for duplicates before appending
                    if not any(item['Category'] == result["Category"] and item['Inspector Name'] == inspector_name for item in inspection_data):
                        inspection_data.append({
                            "Inspector Name": inspector_name,
                            "Inspection Date": inspection_date,
                            "Category": result["Category"],
                            "Assessment": result["Assessment"],
                            "Recommendation": result["Recommendation"]
                        })
            
            # Display the data in a table
            st.table(pd.DataFrame(inspection_data))
    
    # Reset All Inspections Button
    if st.button("Reset All Inspections"):
        reset_all_inspections()
        st.session_state.all_inspections = []
        st.success("All inspections have been reset.")
        st.rerun()

    # Back to Category Selection Button
    if st.button("Back to Category Selection"):
        navigate_to("category_selection")
        st.rerun()

def submit_inspection_assessment():
    if "building_info" not in st.session_state.inspection_data:
        st.warning("Building details are missing. Please start an inspection first.")
    elif "assessment_summary" not in st.session_state.inspection_data or not st.session_state.inspection_data["assessment_summary"]:
        st.warning("No assessment data found. Please complete at least one inspection category.")

        # Back to Category Selection Button
        if st.button("Back to Category Selection"):
            navigate_to("category_selection")
            st.rerun()

    else:
        st.write("### Overall Inspection Assessment")
        
        building_info = st.session_state.inspection_data["building_info"]
        st.write(f"**Building Name**: {building_info.get('building_name', 'Unknown')}")
        st.write(f"**Inspector Name**: {building_info.get('inspector_name', 'Unknown')}")
        st.write(f"**Inspection Date**: {building_info.get('inspection_date', 'Unknown')}")

        # Prepare data for the table
        assessment_data = []
        for category, results in st.session_state.inspection_data["assessment_summary"].items():
            assessment_data.append({
                "Category": category,
                "Assessment": results["assessment"],
                "Recommendation": results["recommendation"]
            })

        # Display the table
        st.table(assessment_data)
        st.success("Inspection assessment submitted successfully!")

        # Save to SQLite
        save_inspection_to_db(
            building_name=building_info.get("building_name", "Unknown"),
            inspector_name=building_info.get("inspector_name", "Unknown"),
            inspection_date=building_info.get("inspection_date", "Unknown"),
            assessment_summary=assessment_data
        )

        # Navigate to another page
        if st.button("Back to Category Selection"):
            navigate_to("category_selection")
            st.rerun()

# Initialize the SQLite database
def init_db():
    conn = sqlite3.connect("inspections.db")
    cursor = conn.cursor()
    # Create table for inspection data if not exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inspections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            building_name TEXT,
            inspector_name TEXT,
            inspection_date TEXT,
            assessment_summary TEXT
        )
    """)
    conn.commit()
    return conn

def save_inspection_to_db(building_name, inspector_name, inspection_date, assessment_summary):
    conn = init_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO inspections (building_name, inspector_name, inspection_date, assessment_summary)
        VALUES (?, ?, ?, ?)
    """, (building_name, inspector_name, inspection_date, json.dumps(assessment_summary)))
    conn.commit()
    conn.close()

def load_inspections_from_db():
    conn = init_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM inspections")
    rows = cursor.fetchall()
    conn.close()
    
    # Convert rows to structured data
    inspections = []
    for row in rows:
        inspections.append({
            "id": row[0],
            "Building Name": row[1],
            "Inspector Name": row[2],
            "Inspection Date": row[3],
            "Assessment Summary": json.loads(row[4])
        })
    return inspections

def reset_all_inspections():
    conn = init_db()
    cursor = conn.cursor()
    # Delete all records from the inspections table
    cursor.execute("DELETE FROM inspections")
    conn.commit()
    conn.close()

# About Us Page
def about_us():
    st.title("About Us")
    st.write("""
    Welcome to InspectTrack, an innovative safety inspection tool designed to streamline and enhance safety protocols on construction sites. Developed by a dedicated team of professionals and engineers, InspectTrack empowers construction workers, project managers, and safety inspectors by providing an efficient platform to manage and track site inspections seamlessly.

    Recognizing the importance of integrating technology into construction practices, our team set out to create a tool that bridges traditional safety measures with modern digital solutions. InspectTrack allows users to input detailed inspection data—ranging from project conditions to equipment usage—ensuring standardized reporting and real-time monitoring of safety practices.

    Through our advanced Python-based system, InspectTrack helps analyze inspection data, generate comprehensive reports, and track ongoing tasks. By identifying potential hazards and ensuring that safety standards are met, we strive to contribute to a safer and more productive construction environment.

    We are committed to continuously improving InspectTrack to meet the ever-changing demands of the construction industry. Join us in our mission to make construction sites safer and more efficient for everyone involved.

    Thank you for choosing InspectTrack. Your safety is our priority!""")
    
    # Exit Button for About Us
    if st.button("Exit"):
        navigate_to("home")
        st.rerun()

# Router 
def main():
    # Check if 'current_page' exists in session state; if not, initialize it to 'home'
    if "current_page" not in st.session_state:
        st.session_state.current_page = "home"

    page_router = {
        "home": home,
        "inspection_setup": inspection_setup,
        "category_selection": category_selection,
        "risk_radar": risk_radar,
        "machine_monitor": machine_monitor,
        "safe_site": safe_site,
        "check_mate": check_mate,
        "eco_guard": eco_guard,
        "about_us": about_us,
        "view_all_inspections": view_all_inspections,  
        "submit_inspection_assessment": submit_inspection_assessment,
        "exit_page": exit_page,
    }

    # Call the function for the current page
    page_router[st.session_state.current_page]()

# Run the app
if __name__ == "__main__":
    main()




