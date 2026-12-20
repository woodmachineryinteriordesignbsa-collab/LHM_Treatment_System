import unittest

from patient_management import Patient, Practitioner
from appointment_management import AppointmentRequest
from medical_records import MedicalRecord
from treatment_management import TreatmentCourse
from cost_estimation import (
    InitialTreatmentCostEstimator,
    CostEstimate
)
from hospital_cost_calculation import HospitalCostCalculation
from external_provider_cost_calculation import ExternalProviderCostCalculation
from system_controller import LHMedicalManagementSystem
from ocl_constraints import (
    validate_appointment_status,
    validate_patient_appointment_match,
    validate_treatment_course_before_initiation,
    validate_cost_estimate
)


class TestAppointmentRequest(unittest.TestCase):
    def setUp(self):
        self.patient = Patient("P01", "Alex", "alex@example.com", "PAT01")

    def test_new_appointment_is_pending(self):
        request = AppointmentRequest(
            "AR01", "18-12-2026", "Consultation", self.patient.person_id
        )
        self.assertEqual(request.status, "Pending")

    def test_valid_status_update(self):
        request = AppointmentRequest(
            "AR01", "18-12-2026", "Consultation", self.patient.person_id
        )
        request.update_status("Approved")
        self.assertEqual(request.status, "Approved")

    def test_invalid_status_is_rejected(self):
        request = AppointmentRequest(
            "AR01", "18-12-2026", "Consultation", self.patient.person_id
        )
        with self.assertRaises(ValueError):
            request.update_status("Unknown")


class TestCostCalculations(unittest.TestCase):
    def test_hospital_cost_calculation(self):
        method = HospitalCostCalculation()
        result = method.calculate_cost(1000, 1.2, 100)
        self.assertEqual(result, 1300)

    def test_external_provider_cost_calculation(self):
        method = ExternalProviderCostCalculation(150)
        result = method.calculate_cost(1000, 1.2, 100)
        self.assertEqual(result, 1450)

    def test_negative_cost_is_rejected(self):
        method = HospitalCostCalculation()
        with self.assertRaises(ValueError):
            method.calculate_cost(-100, 1.0, 0)

    def test_cost_estimate_validation(self):
        valid_estimate = CostEstimate("CE01", 500.0, "HospitalCostCalculation")
        self.assertTrue(validate_cost_estimate(valid_estimate))

        invalid_estimate = CostEstimate("CE02", -1.0, "Test")
        with self.assertRaises(ValueError):
            validate_cost_estimate(invalid_estimate)


class TestOCLConstraints(unittest.TestCase):
    def setUp(self):
        self.patient = Patient("P01", "Alex", "alex@example.com", "PAT01")
        self.practitioner = Practitioner(
            "PR01", "Dr Lee", "doctor@example.com", "DOC01", "Cardiology"
        )
        self.request = AppointmentRequest(
            "AR01", "18-12-2026", "Consultation", self.patient.person_id
        )
        self.course = TreatmentCourse("TC01", self.patient, self.request)

    def test_valid_appointment_status(self):
        self.assertTrue(validate_appointment_status("Pending"))

    def test_invalid_appointment_status(self):
        with self.assertRaises(ValueError):
            validate_appointment_status("Finished")

    def test_patient_appointment_match(self):
        self.assertTrue(
            validate_patient_appointment_match(self.patient, self.request)
        )

    def test_course_cannot_start_without_practitioner(self):
        with self.assertRaises(ValueError):
            validate_treatment_course_before_initiation(self.course)

    def test_course_cannot_start_without_patient_agreement(self):
        self.course.allocate_practitioner(self.practitioner)
        record = MedicalRecord("MR01", self.patient.person_id)
        self.course.attach_medical_record(record)
        estimate = CostEstimate("CE01", 500.0, "HospitalCostCalculation")
        self.course.set_cost_estimate(estimate)

        with self.assertRaises(ValueError):
            validate_treatment_course_before_initiation(self.course)


class TestTreatmentIntegration(unittest.TestCase):
    def test_complete_treatment_initiation(self):
        system = LHMedicalManagementSystem()

        patient = Patient("P01", "Alex", "alex@example.com", "PAT01")
        practitioner = Practitioner(
            "PR01", "Dr Lee", "doctor@example.com", "DOC01", "Cardiology"
        )

        appointment = system.request_appointment(
            patient, "AR01", "18-12-2026", "Consultation"
        )
        course = system.create_treatment_course("TC01", patient, appointment)

        record = MedicalRecord(
            "MR01", patient.person_id,
            allergies=["Penicillin"],
            previous_treatments=["Consultation"]
        )
        system.add_medical_record(record)
        system.allocate_practitioner(course, practitioner)

        history = system.retrieve_medical_history(course)
        self.assertEqual(history["allergies"], ["Penicillin"])

        estimator = InitialTreatmentCostEstimator(HospitalCostCalculation())
        estimate = system.estimate_treatment_cost(
            course, estimator, "CE01", 1000, 1.2, 100
        )
        self.assertEqual(estimate.amount, 1300.0)

        system.record_patient_agreement(course, True)
        status = system.initiate_treatment(course)

        self.assertEqual(status, "Initiated")
        self.assertTrue(course.agreement_recorded)

    def test_patient_disagreement_keeps_course_pending(self):
        system = LHMedicalManagementSystem()
        patient = Patient("P02", "Sam", "sam@example.com", "PAT02")
        practitioner = Practitioner(
            "PR02", "Dr Kim", "kim@example.com", "DOC02", "Surgery"
        )

        appointment = system.request_appointment(
            patient, "AR02", "18-12-2026", "Consultation"
        )
        course = system.create_treatment_course("TC02", patient, appointment)
        system.add_medical_record(MedicalRecord("MR02", patient.person_id))
        system.allocate_practitioner(course, practitioner)

        estimator = InitialTreatmentCostEstimator(HospitalCostCalculation())
        system.estimate_treatment_cost(
            course, estimator, "CE02", 800, 1.0, 50
        )

        system.record_patient_agreement(course, False)
        self.assertEqual(course.status, "Pending")
        with self.assertRaises(ValueError):
            system.initiate_treatment(course)


if __name__ == "__main__":
    unittest.main(verbosity=2)
