class MedicalRecord:
    def __init__(self, record_id, patient_id, allergies=None,
                 previous_treatments=None):
        self.__record_id = record_id
        self.__patient_id = patient_id
        self.__allergies = list(allergies or [])
        self.__previous_treatments = list(previous_treatments or [])

    @property
    def record_id(self):
        return self.__record_id

    @property
    def patient_id(self):
        return self.__patient_id

    @property
    def allergies(self):
        return tuple(self.__allergies)

    @property
    def previous_treatments(self):
        return tuple(self.__previous_treatments)

    def add_allergy(self, allergy):
        if not allergy:
            raise ValueError("Allergy cannot be empty")
        self.__allergies.append(allergy)

    def add_previous_treatment(self, treatment):
        if not treatment:
            raise ValueError("Treatment cannot be empty")
        self.__previous_treatments.append(treatment)

    def get_summary(self):
        return {
            "record_id": self.__record_id,
            "patient_id": self.__patient_id,
            "allergies": list(self.__allergies),
            "previous_treatments": list(self.__previous_treatments)
        }


class MedicalRecordManager:
    def __init__(self):
        self.__records = {}

    def add_record(self, medical_record):
        patient_id = medical_record.patient_id
        if patient_id in self.__records:
            raise ValueError(
                "A medical record already exists for this patient"
            )
        self.__records[patient_id] = medical_record

    def get_record(self, patient_id):
        if patient_id not in self.__records:
            raise ValueError("Medical record not found")
        return self.__records[patient_id]
