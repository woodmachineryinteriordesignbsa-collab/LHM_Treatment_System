from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, person_id, name, contact_details):
        self.__person_id = person_id
        self.__name = name
        self.__contact_details = contact_details

    @property
    def person_id(self):
        return self.__person_id

    @property
    def name(self):
        return self.__name

    @property
    def contact_details(self):
        return self.__contact_details

    def update_contact_details(self, details):
        self.__contact_details = details

    @property
    @abstractmethod
    def role(self):
        pass


class Patient(Person):
    def __init__(self, person_id, name, contact_details, patient_number):
        super().__init__(person_id, name, contact_details)
        self.__patient_number = patient_number
        self.__appointment_requests = []

    @property
    def patient_number(self):
        return self.__patient_number

    @property
    def role(self):
        return "Patient"

    @property
    def appointment_requests(self):
        return tuple(self.__appointment_requests)

    def request_appointment(self, appointment_request):
        self.__appointment_requests.append(appointment_request)
        return appointment_request


class Practitioner(Person):
    def __init__(self, person_id, name, contact_details,
                 practitioner_id, speciality):
        super().__init__(person_id, name, contact_details)
        self.__practitioner_id = practitioner_id
        self.__speciality = speciality

    @property
    def practitioner_id(self):
        return self.__practitioner_id

    @property
    def speciality(self):
        return self.__speciality

    @property
    def role(self):
        return "Practitioner"

    def review_medical_history(self, medical_record):
        return medical_record.get_summary()

    def estimate_treatment_cost(self, estimator, base_cost,
                                complexity_factor=1.0,
                                additional_charges=0):
        return estimator.estimate(
            base_cost, complexity_factor, additional_charges
        )
