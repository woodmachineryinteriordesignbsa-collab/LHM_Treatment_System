class TreatmentCourse:
    def __init__(self, course_id, patient, appointment_request):
        self.__course_id = course_id
        self.__patient = patient
        self.__appointment_request = appointment_request
        self.__practitioner = None
        self.__medical_record = None
        self.__cost_estimate = None
        self.__agreement_recorded = False
        self.__status = "Pending"

    @property
    def course_id(self):
        return self.__course_id

    @property
    def patient(self):
        return self.__patient

    @property
    def appointment_request(self):
        return self.__appointment_request

    @property
    def practitioner(self):
        return self.__practitioner

    @property
    def medical_record(self):
        return self.__medical_record

    @property
    def cost_estimate(self):
        return self.__cost_estimate

    @property
    def agreement_recorded(self):
        return self.__agreement_recorded

    @property
    def status(self):
        return self.__status

    def allocate_practitioner(self, practitioner):
        if practitioner is None:
            raise ValueError("A practitioner must be provided")
        self.__practitioner = practitioner

    def attach_medical_record(self, medical_record):
        if medical_record.patient_id != self.__patient.person_id:
            raise ValueError("Medical record belongs to another patient")
        self.__medical_record = medical_record

    def set_cost_estimate(self, cost_estimate):
        if cost_estimate is None:
            raise ValueError("A cost estimate is required")
        self.__cost_estimate = cost_estimate

    def record_agreement(self, agreed):
        if self.__cost_estimate is None:
            raise ValueError("A cost estimate must exist first")
        self.__agreement_recorded = bool(agreed)

    def initiate_course(self):
        if self.__practitioner is None:
            raise ValueError("A practitioner must be allocated")
        if self.__medical_record is None:
            raise ValueError("Medical history must be reviewed")
        if self.__cost_estimate is None:
            raise ValueError("A cost estimate must be provided")
        if not self.__agreement_recorded:
            raise ValueError("Patient agreement is required")
        self.__status = "Initiated"

    def cancel_course(self):
        if self.__status == "Initiated":
            raise ValueError("An initiated course cannot be cancelled here")
        self.__status = "Cancelled"
