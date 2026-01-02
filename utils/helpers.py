"""
Helper functions for the medical fuzzy system
"""
import json
import os
from datetime import datetime

class Helpers:
    """Utility helper functions"""
    
    @staticmethod
    def validate_input(data, min_val, max_val, param_name):
        """Validate input parameters"""
        if data < min_val or data > max_val:
            raise ValueError(
                f"{param_name} must be between {min_val} and {max_val}. Got {data}"
            )
        return True
    
    @staticmethod
    def save_diagnosis(patient_id, diagnosis_results):
        """Save diagnosis results to a file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"diagnosis_{patient_id}_{timestamp}.json"
        
        # Create output directory if it doesn't exist
        os.makedirs("output", exist_ok=True)
        
        filepath = os.path.join("output", filename)
        
        with open(filepath, 'w') as f:
            json.dump({
                'patient_id': patient_id,
                'timestamp': timestamp,
                'diagnoses': diagnosis_results
            }, f, indent=2)
        
        print(f"Diagnosis saved to {filepath}")
        return filepath
    
    @staticmethod
    def load_patient_data(filename):
        """Load patient data from JSON file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            return data
        except FileNotFoundError:
            print(f"File {filename} not found.")
            return None
        except json.JSONDecodeError:
            print(f"Invalid JSON in file {filename}.")
            return None
    
    @staticmethod
    def print_diagnosis(results):
        """Print diagnosis results in a readable format"""
        print("\n" + "="*60)
        print("MEDICAL DIAGNOSIS REPORT")
        print("="*60)
        
        for result in results:
            print(f"\nDisease: {result['disease']}")
            print(f"Risk Level: {result['risk_level']}")
            print(f"Risk Percentage: {result['risk_percentage']}%")
            
            if result['disease'] == 'Diabetes':
                print(f"Blood Sugar: {result['blood_sugar']} mg/dL")
                print(f"BMI: {result['bmi']} kg/m²")
            elif result['disease'] == 'Hypertension':
                print(f"Blood Pressure: {result['bp_systolic']}/{result['bp_diastolic']} mmHg")
                print(f"BMI: {result['bmi']} kg/m²")
            
            print("-"*40)