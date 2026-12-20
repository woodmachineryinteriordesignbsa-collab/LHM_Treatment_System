from patient_management import Patient, Practitioner
from medical_records import MedicalRecord
from cost_estimation import InitialTreatmentCostEstimator
from hospital_cost_calculation import HospitalCostCalculation
from external_provider_cost_calculation import ExternalProviderCostCalculation
from system_controller import LHMedicalManagementSystem


def main():
    system = LHMedicalManagementSystem()

    patient = Patient(
        "P001", "Alex Morgan", "alex@example.com", "PAT001"
    )
    practitioner = Practitioner(
        "PR001", "Dr. Sarah Lee", "sarah@hospital.com",
        "DOC001", "General Medicine"
    )

    appointment = system.request_appointment(
        patient, "AR001", "18-12-2026", "Initial Consultation"
    )
    print("Appointment request created:", appointment.status)

    course = system.create_treatment_course("TC001", patient, appointment)

    medical_record = MedicalRecord(
        "MR001", patient.person_id,
        allergies=["Penicillin"],
        previous_treatments=["Previous consultation"]
    )
    system.add_medical_record(medical_record)

    system.allocate_practitioner(course, practitioner)
    print("Practitioner allocated:", practitioner.name)

    history = system.retrieve_medical_history(course)
    print("Medical history:", history)

    hospital_estimator = InitialTreatmentCostEstimator(
        HospitalCostCalculation()
    )
    estimate = system.estimate_treatment_cost(
        course, hospital_estimator, "CE001",
        base_cost=1000, complexity_factor=1.2, additional_charges=100
    )
    print("Estimated cost: AED", estimate.amount)
    print("Calculation method:", estimate.calculation_method)

    patient_agrees = True
    system.record_patient_agreement(course, patient_agrees)

    if patient_agrees:
        system.initiate_treatment(course)
        print("Treatment course status:", course.status)
    else:
        print("Patient did not agree. Course remains pending.")

    external_estimator = InitialTreatmentCostEstimator(
        ExternalProviderCostCalculation(provider_fee=150)
    )
    external_estimate = external_estimator.create_estimate(
        "CE002", base_cost=1000, complexity_factor=1.2,
        additional_charges=100
    )
    print("Alternative external provider estimate: AED",
          external_estimate.amount)


if __name__ == "__main__":
    main()
