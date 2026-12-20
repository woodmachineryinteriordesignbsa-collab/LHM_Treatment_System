from appointment_management import AppointmentManager
from medical_records import MedicalRecordManager
from treatment_management import TreatmentCourse


class LHMedicalManagementSystem:
    def __init__(self):
        self.appointment_manager = AppointmentManager()
        self.medical_record_manager = MedicalRecordManager()
        self.__treatment_courses = []

    @property
    def treatment_courses(self):
        return tuple(self.__treatment_courses)

    def request_appointment(self, patient, request_id, request_date,
                            appointment_type):
        return self.appointment_manager.create_request(
            patient, request_id, request_date, appointment_type
        )

    def create_treatment_course(self, course_id, patient, request):
        if request.patient_id != patient.person_id:
            raise ValueError("Appointment request belongs to another patient")
        course = TreatmentCourse(course_id, patient, request)
        self.__treatment_courses.append(course)
        return course

    def add_medical_record(self, medical_record):
        self.medical_record_manager.add_record(medical_record)

    def allocate_practitioner(self, course, practitioner):
        course.allocate_practitioner(practitioner)

    def retrieve_medical_history(self, course):
        if course.practitioner is None:
            raise ValueError("Allocate a practitioner before reviewing history")
        record = self.medical_record_manager.get_record(
            course.patient.person_id
        )
        course.attach_medical_record(record)
        return course.practitioner.review_medical_history(record)

    def estimate_treatment_cost(self, course, estimator, estimate_id,
                                base_cost, complexity_factor=1.0,
                                additional_charges=0):
        if course.practitioner is None:
            raise ValueError("Allocate a practitioner before estimating cost")
        estimate = estimator.create_estimate(
            estimate_id, base_cost, complexity_factor, additional_charges
        )
        course.set_cost_estimate(estimate)
        return estimate

    def record_patient_agreement(self, course, agreed):
        course.record_agreement(agreed)

    def initiate_treatment(self, course):
        course.initiate_course()
        return course.status
