class AppointmentRequest:
    ALLOWED_STATUSES = ("Pending", "Approved", "Cancelled")

    def __init__(self, request_id, request_date, appointment_type,
                 patient_id):
        self.__request_id = request_id
        self.__request_date = request_date
        self.__appointment_type = appointment_type
        self.__patient_id = patient_id
        self.__status = "Pending"

    @property
    def request_id(self):
        return self.__request_id

    @property
    def request_date(self):
        return self.__request_date

    @property
    def appointment_type(self):
        return self.__appointment_type

    @property
    def patient_id(self):
        return self.__patient_id

    @property
    def status(self):
        return self.__status

    def update_status(self, new_status):
        if new_status not in self.ALLOWED_STATUSES:
            raise ValueError("Invalid appointment status")
        self.__status = new_status


class AppointmentManager:
    def __init__(self):
        self.__requests = []

    @property
    def requests(self):
        return tuple(self.__requests)

    def create_request(self, patient, request_id, request_date,
                       appointment_type):
        request = AppointmentRequest(
            request_id, request_date, appointment_type, patient.person_id
        )
        patient.request_appointment(request)
        self.__requests.append(request)
        return request

    def find_request(self, request_id):
        for request in self.__requests:
            if request.request_id == request_id:
                return request
        raise ValueError("Appointment request not found")
